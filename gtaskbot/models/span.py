import uuid
from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    String,
    Text,
    DateTime,
    ForeignKey,
    Integer,
    JSON,
    Enum as SQLEnum
)
from sqlalchemy.dialects.postgresql import UUID

from gtaskbot.database.base import Base
from gtaskbot.schemas.enum import SpanType, SpanStatus


class Span(Base):
    __tablename__ = "spans"

    span_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    trace_id = Column(
        UUID(as_uuid=True),
        ForeignKey("traces.trace_id"),
        nullable=False,
        index=True
    )

    parent_span_id = Column(
        UUID(as_uuid=True),
        ForeignKey("spans.span_id"),
        nullable=True,
        index=True
    )

    # Span identification
    name = Column(String(150), nullable=False)
    type = Column(SQLEnum(SpanType), nullable=False)
    agent = Column(String(100), nullable=True)

    status = Column(
        SQLEnum(SpanStatus),
        nullable=False,
        default=SpanStatus.RUNNING
    )

    # Execution details
    input = Column(JSON, nullable=True)
    output = Column(JSON, nullable=True)
    error = Column(Text, nullable=True)

    # LLM details
    model = Column(String(100), nullable=True)
    provider = Column(String(50), nullable=True)

    input_tokens = Column(Integer, nullable=True)
    output_tokens = Column(Integer, nullable=True)
    total_tokens = Column(Integer, nullable=True)

    # Timing
    started_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    completed_at = Column(DateTime(timezone=True), nullable=True)