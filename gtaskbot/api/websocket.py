from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()

@router.websocket("/ws/chat")
async def chat(websocket: WebSocket):
    
    await websocket.accept()
    try:
        while True:
            user_message = await websocket.receive_text()
            # store user message in db
            # invoke langgraph
            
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
                    "message_id": "msg_001",
                    "message": "Response will appear here.",
                    "trace_id": "trace_001"
                }
            })

    except WebSocketDisconnect:
        print("WebSocket client disconnected")