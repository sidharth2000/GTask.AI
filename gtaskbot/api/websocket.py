from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from gtaskbot.service.message_persistance_service import store_message
from gtaskbot.schemas.enum import MessageRole

router = APIRouter()

@router.websocket("/ws/chat")
async def chat(websocket: WebSocket):
    
    await websocket.accept()
    try:
        while True:
            # Get incoming user message
            user_message = await websocket.receive_text()
            # Sync store user message in DB first
            store_message(role=MessageRole.USER,content=user_message)
            # invoke langgraph
            # todo
            # stream progress
            await websocket.send_json({
                "status": "in_progress",
                "data": {
                    "message": "Understanding your request"
                }
            })

            # once actually completed
            await websocket.send_json({
                "status": "completed",
                "data": {
                    "message": "Response will appear here.",
                    "trace_id": "trace_001"
                }
            })

    except WebSocketDisconnect:
        print("WebSocket client disconnected")