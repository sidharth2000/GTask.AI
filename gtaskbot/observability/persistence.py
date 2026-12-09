
from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import update

from gtaskbot.database.session import AsyncSessionLocal
from gtaskbot.models.trace import Trace
from gtaskbot.models.span import Span
from gtaskbot.schemas.enum import TraceStatus, SpanStatus


async def create_trace(trace_id: UUID) -> None:
    """Create a new trace."""

    async with AsyncSessionLocal() as db:
        trace = Trace(
            trace_id=trace_id,
            status=TraceStatus.RUNNING
        )

        db.add(trace)
        await db.commit()


async def update_trace(
    trace_id: UUID,
    status: TraceStatus
) -> None:
    """Update trace status and completion timestamp."""

    async with AsyncSessionLocal() as db:
        await db.execute(
            update(Trace)
            .where(Trace.trace_id == trace_id)
            .values(
                status=status,
                completed_at=datetime.now(timezone.utc)
            )
        )

        await db.commit()


async def create_span(
    span_data: dict
) -> None:
    """Persist a new span."""

    async with AsyncSessionLocal() as db:
        span = Span(**span_data)

        db.add(span)
        await db.commit()


async def update_span(
    span_id: UUID,
    status: SpanStatus,
    output: dict | list | str | None = None,
    error: str | None = None,
    input_tokens: int | None = None,
    output_tokens: int | None = None,
    total_tokens: int | None = None
) -> None:
    """Update span execution details."""

    values = {
        "status": status,
        "output": output,
        "error": error,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
        "completed_at": datetime.now(timezone.utc)
    }

    async with AsyncSessionLocal() as db:
        await db.execute(
            update(Span)
            .where(Span.span_id == span_id)
            .values(**values)
        )

        await db.commit()
