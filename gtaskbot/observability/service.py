
import asyncio
import logging
from contextvars import Token
from uuid import UUID, uuid4

from gtaskbot.observability.context import (
    get_trace_id,
    get_span_id,
    set_span_context,
    reset_span_context
)

from gtaskbot.observability.event import (
    ObservabilityEvent,
    SpanEventData
)

from gtaskbot.observability.broadcaster import broadcaster
from gtaskbot.observability import persistence

from gtaskbot.schemas.enum import SpanType, SpanStatus, TraceStatus


logger = logging.getLogger(__name__)


class ObservabilityService:

    def __init__(self):
        self.queue = asyncio.Queue()
        self.worker_task = None

    # --------------------------------------------------
    # Async persistence worker
    # --------------------------------------------------

    async def start_worker(self):
        """Start the background persistence worker."""

        if self.worker_task is None or self.worker_task.done():
            self.worker_task = asyncio.create_task(
                self._persistence_worker()
            )

    async def _persistence_worker(self):
        """Process database operations sequentially."""

        while True:
            operation = await self.queue.get()

            try:
                if operation is None:
                    return

                func, args, kwargs = operation
                await func(*args, **kwargs)

            except Exception:
                logger.exception("Observability persistence failed")

            finally:
                self.queue.task_done()

    def enqueue_persistence(self, func, *args, **kwargs):
        """Queue a database operation without blocking execution."""

        if self.worker_task is None or self.worker_task.done():
            raise RuntimeError(
                "Observability persistence worker is not running"
            )

        self.queue.put_nowait((func, args, kwargs))

    async def stop_worker(self):
        """Flush pending operations and stop the worker."""

        if self.worker_task is None:
            return

        await self.queue.join()

        self.queue.put_nowait(None)

        await self.worker_task

        self.worker_task = None

    # --------------------------------------------------
    # Event broadcasting
    # --------------------------------------------------

    async def broadcast_event(
        self,
        trace_id: UUID,
        event: ObservabilityEvent
    ):
        try:
            await broadcaster.broadcast(trace_id, event)

        except Exception:
            logger.exception("Observability broadcasting failed")

    # --------------------------------------------------
    # Span lifecycle
    # --------------------------------------------------

    async def start_span(
        self,
        name: str,
        span_type: SpanType,
        agent: str | None = None,
        input_data: dict | list | str | None = None
    ) -> tuple[UUID, UUID | None, UUID, Token]:

        trace_id = get_trace_id()

        if trace_id is None:
            raise RuntimeError("No active trace context")

        span_id = uuid4()

        # Capture parent before setting the new span.
        parent_span_id = get_span_id()

        # Set this span as the current span.
        context_token = set_span_context(span_id)

        span_data = {
            "span_id": span_id,
            "trace_id": trace_id,
            "parent_span_id": parent_span_id,
            "name": name,
            "type": span_type,
            "agent": agent,
            "status": SpanStatus.RUNNING,
            "input": input_data
        }

        self.enqueue_persistence(
            persistence.create_span,
            span_data
        )

        event = ObservabilityEvent(
            data=SpanEventData(
                trace_id=trace_id,
                span_id=span_id,
                parent_span_id=parent_span_id,
                name=name,
                type=span_type,
                status=SpanStatus.RUNNING,
                input=input_data
            )
        )

        await self.broadcast_event(trace_id, event)

        return span_id, parent_span_id, trace_id, context_token

    async def finish_span(
        self,
        span_id: UUID,
        parent_span_id: UUID | None,
        trace_id: UUID,
        context_token: Token,
        name: str,
        span_type: SpanType,
        status: SpanStatus,
        output: dict | list | str | None = None,
        error: str | None = None,
        input_tokens: int | None = None,
        output_tokens: int | None = None,
        total_tokens: int | None = None
    ):
        event = ObservabilityEvent(
            data=SpanEventData(
                trace_id=trace_id,
                span_id=span_id,
                parent_span_id=parent_span_id,
                name=name,
                type=span_type,
                status=status,
                output=output,
                error=error
            )
        )

        try:
            self.enqueue_persistence(
                persistence.update_span,
                span_id,
                status,
                output,
                error,
                input_tokens,
                output_tokens,
                total_tokens
            )

            await self.broadcast_event(trace_id, event)

        finally:
            reset_span_context(context_token)

    # --------------------------------------------------
    # Trace lifecycle
    # --------------------------------------------------

    async def finish_trace(
        self,
        trace_id: UUID,
        status: TraceStatus
    ):
        self.enqueue_persistence(
            persistence.update_trace,
            trace_id,
            status
        )


# Shared service instance
observability_service = ObservabilityService()
