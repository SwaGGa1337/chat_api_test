from datetime import datetime
from pydantic import BaseModel, Field


class MessageCreate(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000, strip_whitespace=True)


class MessageOut(BaseModel):
    id: int
    chat_id: int
    text: str
    created_at: datetime

    class Config:
        from_attributes = True
