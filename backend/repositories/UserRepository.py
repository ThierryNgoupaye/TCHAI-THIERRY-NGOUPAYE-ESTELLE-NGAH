from sqlalchemy import select
from sqlalchemy.orm import Session, scoped_session

from backend.models.User import User
from backend.repositories.BaseRepository import BaseRepository


class UserRepository(BaseRepository[User, int]):

    def __init__(self, session: scoped_session[Session]):
        super().__init__(User, session)

    def find_by_email(self, email: str) -> User | None:
        stmt = select(User).where(User.email == email)
        return self._session.scalars(stmt).one_or_none()

    def exists_by_email(self, email: str) -> bool:
        return self.find_by_email(email) is not None