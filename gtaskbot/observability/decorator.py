
import functools
import inspect
import logging

from typing import Any

from pydantic import BaseModel
import asyncio

from gtaskbot.observability.service import observability_service
from gtaskbot.schemas.enum import SpanType, SpanStatus


logger = logging.getLogger(__name__)


def serialize_value(value: Any):
    """Convert values into JSON-serializable representations."""

    if isinstance(value, BaseModel):
        return value.model_dump(mode="json")

    if isinstance(value, dict):
        return {
            str(key): serialize_value(item)
            for key, item in value.items()
        }

    if isinstance(value, (list, tuple, set)):
        return [serialize_value(item) for item in value]

    if isinstance(value, (str, int, float, bool)) or value is None:
        return value

    return str(value)


def observe(
    name: str | None = None,
    span_type: SpanType = SpanType.NODE,
    agent: str | None = None
):
    """
    Observe an async function and record its execution as a span.

    Args:
        name: Display name for the span.
        span_type: AGENT, LLM, TOOL or NODE.
        agent: Agent name when observing an agent execution.
    """

    def decorator(func):

        if not inspect.iscoroutinefunction(func):
            raise TypeError(
                "@observe can only be used with async functions"
            )

        span_name = name or func.__name__

        @functools.wraps(func)
        async def wrapper(*args, **kwargs):

            # Capture function inputs.
            input_data = {
                "args": serialize_value(args),
                "kwargs": serialize_value(kwargs)
            }

            # Start the span.
            (
                span_id,
                parent_span_id,
                trace_id,
                context_token
            ) = await observability_service.start_span(
                name=span_name,
                span_type=span_type,
                agent=agent,
                input_data=input_data
            )

            try:
                # Execute the actual function.
                result = await func(*args, **kwargs)

                # Mark successful execution.
                await observability_service.finish_span(
                    span_id=span_id,
                    parent_span_id=parent_span_id,
                    trace_id=trace_id,
                    context_token=context_token,
                    name=span_name,
                    span_type=span_type,
                    status=SpanStatus.COMPLETED,
                    output=serialize_value(result)
                )

                return result

            except asyncio.CancelledError:
                # Execution was explicitly cancelled.
                await observability_service.finish_span(
                    span_id=span_id,
                    parent_span_id=parent_span_id,
                    trace_id=trace_id,
                    context_token=context_token,
                    name=span_name,
                    span_type=span_type,
                    status=SpanStatus.INTERRUPTED,
                    error="Execution cancelled"
                )

                raise

            except Exception as exc:
                # Function failed.
                await observability_service.finish_span(
                    span_id=span_id,
                    parent_span_id=parent_span_id,
                    trace_id=trace_id,
                    context_token=context_token,
                    name=span_name,
                    span_type=span_type,
                    status=SpanStatus.FAILED,
                    error=str(exc)
                )

                raise

        return wrapper

    return decorator
