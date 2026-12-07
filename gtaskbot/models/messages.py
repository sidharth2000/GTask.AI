import uuid
from datetime import datetime,timezone

from sqlalchemy import Column, Text, DateTime, ForeignKey, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID

from gtaskbot.database.base import Base
from gtaskbot.schemas.enum import MessageRole


class Message(Base):
    __tablename__ = "messages"

    message_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    role = Column(SQLEnum(MessageRole),nullable=False)
    content = Column(Text, nullable=False)
    trace_id = Column(UUID(as_uuid=True),ForeignKey("traces.trace_id"),nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))