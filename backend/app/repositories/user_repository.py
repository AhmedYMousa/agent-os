from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    def __init__(self, session: Session):
        self.session = session

    def create_user(self, email: str):
        user = User(email=email)
        self.session.add(user)
        self.session.flush()
