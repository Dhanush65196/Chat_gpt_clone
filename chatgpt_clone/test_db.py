from app.database.database import SessionLocal
from app.repositories.user_repository import user_repository
from app.repositories.session_repository import session_repository
from app.repositories.message_repository import message_repository

db = SessionLocal()

try:
    user = user_repository.create_user(
        db=db,
        username="testuser",
        email="test@example.com",
    )

    session = session_repository.create_session(
        db=db,
        user_id=user.id,
    )

    message_repository.save_message(
        db=db,
        session_id=session.id,
        role="user",
        content="Hello Database",
    )

    history = message_repository.get_history(
        db=db,
        session_id=session.id,
    )

    print(user)
    print(session)
    print(history)

finally:
    db.close()