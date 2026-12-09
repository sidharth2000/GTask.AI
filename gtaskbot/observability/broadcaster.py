
from uuid import UUID

from fastapi import WebSocket

from gtaskbot.observability.event import ObservabilityEvent


class ObservabilityBroadcaster:

    def __init__(self):
        # One trace can have multiple WebSocket subscribers
        self.connections: dict[UUID, set[WebSocket]] = {}

    async def register(
        self,
        trace_id: UUID,
        websocket: WebSocket
    ) -> None:
        """Register a WebSocket subscriber for a trace."""

        if trace_id not in self.connections:
            self.connections[trace_id] = set()

        self.connections[trace_id].add(websocket)

    async def unregister(
        self,
        trace_id: UUID,
        websocket: WebSocket
    ) -> None:
        """Remove a WebSocket subscriber."""

        subscribers = self.connections.get(trace_id)

        if subscribers:
            subscribers.discard(websocket)

            if not subscribers:
                self.connections.pop(trace_id, None)

    async def broadcast(
        self,
        trace_id: UUID,
        event: ObservabilityEvent
    ) -> None:
        """Broadcast an event to all subscribers of a trace."""

        subscribers = self.connections.get(trace_id)

        if not subscribers:
            return

        disconnected = set()

        for websocket in subscribers.copy():
            try:
                await websocket.send_json(
                    event.model_dump(mode="json")
                )
            except Exception:
                disconnected.add(websocket)

        # Remove connections that failed to receive the event
        for websocket in disconnected:
            await self.unregister(trace_id, websocket)


# Shared broadcaster instance
broadcaster = ObservabilityBroadcaster()
