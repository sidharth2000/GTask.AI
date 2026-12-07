from typing import Literal, Any
from pydantic import BaseModel


class WebSocketEvent(BaseModel):
    status: Literal["in_progress", "completed"]
    data: dict[str, Any]