import logging
from fastapi import FastAPI

from app.api import chats

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Chat API",
    description="API для управления чатами и сообщениями",
    version="1.0.0",
)

app.include_router(chats.router)


@app.get("/")
async def root():
    return {"message": "Chat API is running"}
