from fastapi import FastAPI
from gtaskbot.api.websocket import router as websocket_router
import uvicorn

app = FastAPI()

app.include_router(websocket_router)

if __name__ == "__main__":
    uvicorn.run("gtaskbot.main:app", reload=True)