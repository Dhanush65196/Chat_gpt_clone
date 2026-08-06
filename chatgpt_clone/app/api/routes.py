from fastapi import APIRouter

from app.schemas.chat import ChatRequest, ChatResponse
from app.schemas.session import SessionResponse
from app.repositories.chat_repository import chat_repository
from app.services.chat_service import chat

router = APIRouter()


@router.get("/")
async def health():
    return {
        "status": "ok"
    }


@router.post(
    "/session",
    response_model=SessionResponse
)
async def create_session():

    session_id = chat_repository.create_session()

    return SessionResponse(
        session_id=session_id
    )


@router.post(
    "/chat",
    response_model=ChatResponse
)
async def chat_endpoint(request: ChatRequest):

    response = chat(
        session_id=request.session_id,
        message=request.message
    )

    return ChatResponse(
        response=response
    )