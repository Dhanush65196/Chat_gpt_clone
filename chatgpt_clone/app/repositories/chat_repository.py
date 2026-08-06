from app.managers.session_manager import session_manager


class ChatRepository:
    """
    Handles chat data storage and retrieval.
    """

    def create_session(self) -> str:
        return session_manager.create()

    def session_exists(self, session_id: str) -> bool:
        return session_manager.exists(session_id)

    def save_message(
        self,
        session_id: str,
        role: str,
        content: str,
    ):
        session_manager.add_message(
            session_id,
            role,
            content,
        )

    def get_history(self, session_id: str):
        return session_manager.get_messages(session_id)


chat_repository = ChatRepository()