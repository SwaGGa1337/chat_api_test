from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class Message(Base):
    __tablename__ = "message"

    id: int = Column(Integer, primary_key=True, index=True)
    chat_id: int = Column(
        Integer,
        ForeignKey("chat.id", ondelete="CASCADE"),
        nullable=False,
    )
    text: str = Column(String(5000), nullable=False)
    created_at: datetime = Column(DateTime, default=datetime.utcnow, nullable=False)

    chat = relationship("Chat", back_populates="messages")
