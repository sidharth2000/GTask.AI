from datetime import datetime, timezone
from uuid import UUID

from pydantic import BaseModel, Field

from gtaskbot.schemas.enum import SpanType, SpanStatus


class SpanEventData(BaseModel):
    trace_id: UUID
    span_id: UUID
    parent_span_id: UUID | None = None

    name: str
    type: SpanType
    status: SpanStatus

    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    input: dict | list | str | None = None
    output: dict | list | str | None = None
    error: str | None = None


class ObservabilityEvent(BaseModel):
    data: SpanEventData