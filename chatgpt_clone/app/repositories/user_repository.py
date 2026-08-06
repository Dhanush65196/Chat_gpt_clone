from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:

    def create_user(
        self,
        db: Session,
        username: str,
        email: str,
    ) -> User:

        user = User(
            username=username,
            email=email,
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    def get_user_by_id(
        self,
        db: Session,
        user_id: int,
    ):

        return (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    def get_user_by_email(
        self,
        db: Session,
        email: str,
    ):

        return (
            db.query(User)
            .filter(User.email == email)
            .first()
        )


user_repository = UserRepository()