import logging
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status

from app.models.chat import Chat
from app.models.message import Message
from app.schemas.chat import ChatCreate, ChatOut, ChatWithMessages
from app.schemas.message import MessageCreate, MessageOut

logger = logging.getLogger(__name__)


async def create_chat(db: AsyncSession, chat_data: ChatCreate) -> ChatOut:
    chat = Chat(title=chat_data.title)
    db.add(chat)
    await db.commit()
    await db.refresh(chat)
    logger.info("Chat created: id=%d, title=%s", chat.id, chat.title)
    return ChatOut.model_validate(chat)


async def get_chat_by_id(db: AsyncSession, chat_id: int) -> Optional[Chat]:
    result = await db.execute(select(Chat).where(Chat.id == chat_id))
    return result.scalar_one_or_none()


async def create_message(
    db: AsyncSession,
    chat_id: int,
    message_data: MessageCreate,
) -> MessageOut:
    chat = await get_chat_by_id(db, chat_id)
    if chat is None:
        logger.warning("Chat not found: chat_id=%d", chat_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat not found",
        )

    message = Message(chat_id=chat_id, text=message_data.text)
    db.add(message)
    await db.commit()
    await db.refresh(message)
    return MessageOut.model_validate(message)


async def get_chat_with_messages(
    db: AsyncSession,
    chat_id: int,
    limit: int = 20,
) -> ChatWithMessages:
    chat = await get_chat_by_id(db, chat_id)
    if chat is None:
        logger.warning("Chat not found: chat_id=%d", chat_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat not found",
        )

    max_limit = min(limit, 100)
    result = await db.execute(
        select(Message)
        .where(Message.chat_id == chat_id)
        .order_by(Message.created_at.asc())
        .limit(max_limit)
    )
    messages = list(result.scalars().all())

    try:
        messages_out = [MessageOut.model_validate(msg) for msg in messages]
        
        chat_data = ChatWithMessages(
            id=chat.id,
            title=chat.title,
            created_at=chat.created_at,
            messages=messages_out,
        )
        return chat_data
    except Exception as e:
        logger.error("Error creating ChatWithMessages: %s", str(e), exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}",
        )


async def delete_chat(db: AsyncSession, chat_id: int) -> None:
    chat = await get_chat_by_id(db, chat_id)
    if chat is None:
        logger.warning("Chat not found: chat_id=%d", chat_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat not found",
        )

    await db.delete(chat)
    await db.commit()
    logger.info("Chat deleted: id=%d, title=%s", chat.id, chat.title)
