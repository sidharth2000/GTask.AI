import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID

from gtaskbot.database.base import Base
from gtaskbot.schemas.enum import TraceStatus


class Trace(Base):
    __tablename__ = "traces"

    trace_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    status = Column(
        SQLEnum(TraceStatus),
        nullable=False,
        default=TraceStatus.RUNNING
    )

    started_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    completed_at = Column(DateTime(timezone=True), nullable=True)