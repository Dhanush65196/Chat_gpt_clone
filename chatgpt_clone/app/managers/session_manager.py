from app.schemas.session import create_session


class SessionManager:
    """
    Manages active chat sessions.
    """

    def __init__(self):
        self.sessions = {}

    def create(self) -> str:
        """
        Create a new session.
        """
        session_id = create_session()

        self.sessions[session_id] = []

        return session_id

    def exists(self, session_id: str) -> bool:
        """
        Check whether a session exists.
        """
        return session_id in self.sessions

    def get_messages(self, session_id: str) -> list:
        """
        Return all messages for a session.
        """
        return self.sessions.get(session_id, [])

    def add_message(
        self,
        session_id: str,
        role: str,
        content: str,
    ):
        """
        Add a message to a session.
        """
        self.sessions[session_id].append(
            {
                "role": role,
                "content": content,
            }
        )


session_manager = SessionManager()