from typing import Annotated
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.chat import ChatCreate, ChatOut, ChatWithMessages
from app.schemas.message import MessageCreate, MessageOut
from app.services.chat_service import (
    create_chat as create_chat_service,
    create_message as create_message_service,
    get_chat_with_messages,
    delete_chat as delete_chat_service,
)

router = APIRouter(prefix="/chats", tags=["chats"])


@router.post("/", response_model=ChatOut, status_code=status.HTTP_201_CREATED)
async def create_chat(
    chat_data: ChatCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> ChatOut:
    return await create_chat_service(db, chat_data)


@router.post(
    "/{chat_id}/messages/",
    response_model=MessageOut,
    status_code=status.HTTP_201_CREATED,
)
async def create_message(
    chat_id: int,
    message_data: MessageCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> MessageOut:
    return await create_message_service(db, chat_id, message_data)


@router.get("/{chat_id}", response_model=ChatWithMessages)
async def get_chat(
    chat_id: int,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    db: Annotated[AsyncSession, Depends(get_db)] = ...,
) -> ChatWithMessages:
    return await get_chat_with_messages(db, chat_id, limit)


@router.delete("/{chat_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_chat(
    chat_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> None:
    await delete_chat_service(db, chat_id)
