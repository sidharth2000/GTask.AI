from uuid import UUID

from gtaskbot.database.session import SessionLocal
from gtaskbot.models.message import Message
from gtaskbot.schemas.enum import MessageRole


def store_message(
    role: MessageRole,
    content: str,
    trace_id: UUID | None = None
) -> Message:

    with SessionLocal() as db:
        message = Message(
            role=role,
            content=content,
            trace_id=trace_id
        )

        db.add(message)
        db.commit()
        db.refresh(message)

        return message