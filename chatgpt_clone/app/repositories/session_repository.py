from sqlalchemy.orm import Session

from app.models.session import ChatSession


class SessionRepository:

    def create_session(
        self,
        db: Session,
        user_id: int,
        title: str = "New Chat",
    ) -> ChatSession:

        session = ChatSession(
            user_id=user_id,
            title=title,
        )

        db.add(session)
        db.commit()
        db.refresh(session)

        return session

    def get_session(
        self,
        db: Session,
        session_id: int,
    ):

        return (
            db.query(ChatSession)
            .filter(ChatSession.id == session_id)
            .first()
        )


session_repository = SessionRepository()