from pydantic import BaseModel
from uuid import uuid4


class SessionResponse(BaseModel):
    session_id: str


def create_session() -> str:
    """
    Generate a unique session ID.
    """
    return str(uuid4())