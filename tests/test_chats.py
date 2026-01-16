import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_chat(client: AsyncClient):
    response = await client.post(
        "/chats/",
        json={"title": "Test Chat"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Chat"
    assert "id" in data
    assert "created_at" in data


@pytest.mark.asyncio
async def test_send_message_to_nonexistent_chat(client: AsyncClient):
    response = await client.post(
        "/chats/99999/messages/",
        json={"text": "Test message"},
    )
    assert response.status_code == 404
    assert "Chat not found" in response.json()["detail"]


@pytest.mark.asyncio
async def test_create_message_and_get_chat(client: AsyncClient):
    chat_response = await client.post(
        "/chats/",
        json={"title": "Test Chat"},
    )
    assert chat_response.status_code == 201
    chat_id = chat_response.json()["id"]

    message_response = await client.post(
        f"/chats/{chat_id}/messages/",
        json={"text": "Hello, world!"},
    )
    assert message_response.status_code == 201
    message_data = message_response.json()
    assert message_data["text"] == "Hello, world!"
    assert message_data["chat_id"] == chat_id

    get_response = await client.get(f"/chats/{chat_id}")
    assert get_response.status_code == 200
    chat_data = get_response.json()
    assert chat_data["id"] == chat_id
    assert len(chat_data["messages"]) == 1
    assert chat_data["messages"][0]["text"] == "Hello, world!"


@pytest.mark.asyncio
async def test_delete_chat(client: AsyncClient):
    chat_response = await client.post(
        "/chats/",
        json={"title": "Test Chat"},
    )
    chat_id = chat_response.json()["id"]

    delete_response = await client.delete(f"/chats/{chat_id}")
    assert delete_response.status_code == 204

    get_response = await client.get(f"/chats/{chat_id}")
    assert get_response.status_code == 404
