from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.storage import delete_conversation, list_conversations, load_conversation

router = APIRouter(tags=["conversations"])


class ConversationSummary(BaseModel):
    id: str
    title: str
    updated_at: str


@router.get("/conversations", response_model=list[ConversationSummary])
def get_conversations() -> list[ConversationSummary]:
    return [ConversationSummary(**item) for item in list_conversations()]


@router.get("/conversations/{conversation_id}")
def get_conversation(conversation_id: str) -> dict:
    data = load_conversation(conversation_id)
    if data is None:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return data


@router.delete("/conversations/{conversation_id}", status_code=204)
def remove_conversation(conversation_id: str) -> None:
    if not delete_conversation(conversation_id):
        raise HTTPException(status_code=404, detail="Conversation not found")
