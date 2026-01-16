from datetime import datetime
from typing import List
from pydantic import BaseModel, Field

from app.schemas.message import MessageOut


class ChatCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, strip_whitespace=True)


class ChatOut(BaseModel):
    id: int
    title: str
    created_at: datetime

    class Config:
        from_attributes = True


class ChatWithMessages(ChatOut):
    messages: List[MessageOut] = []

    class Config:
        from_attributes = True
