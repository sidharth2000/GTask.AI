from fastapi import FastAPI
import uvicorn

from gtaskbot.api.websocket import router as websocket_router
from gtaskbot.database.base import Base
from gtaskbot.database.session import engine

# Register models with SQLAlchemy metadata
from gtaskbot.models.message import Message
from gtaskbot.models.trace import Trace
# from gtaskbot.models.span import Span

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(websocket_router)

if __name__ == "__main__":
    uvicorn.run("gtaskbot.main:app", reload=True)