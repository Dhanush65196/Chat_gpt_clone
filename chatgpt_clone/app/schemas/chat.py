from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    session_id: str = Field(
        ...,
        description="Unique session ID"
    )

    message: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="User message"
    )


class ChatResponse(BaseModel):
    response: str