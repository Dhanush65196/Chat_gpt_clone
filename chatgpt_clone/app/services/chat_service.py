from app.llm.llm_client import generate_response
from app.repositories.chat_repository import chat_repository


def chat(
    session_id: str,
    message: str,
) -> str:
    """
    Process a chat request using the complete conversation history.
    """

    # Check if the session exists
    if not chat_repository.session_exists(session_id):
        raise ValueError("Session not found")

    # Save the user's message
    chat_repository.save_message(
        session_id=session_id,
        role="user",
        content=message,
    )

    # Get the complete conversation history
    history = chat_repository.get_history(session_id)

    # Send the entire history to the LLM
    response = generate_response(history)

    # Save the AI response
    chat_repository.save_message(
        session_id=session_id,
        role="assistant",
        content=response,
    )

    return response