from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database.models import User
from app.repositories.base_repository import BaseRepository

class UserRepository(BaseRepository):
    """Repository for managing User data."""

    def __init__(self, session: Session):
        super().__init__(session, User)

    def create(self, email: str, hashed_password: str, first_name: Optional[str] = None,
               last_name: Optional[str] = None, is_active: bool = True) -> User:
        """Creates a new user."""
        return super().create(
            email=email,
            hashed_password=hashed_password,
            first_name=first_name,
            last_name=last_name,
            is_active=is_active
        )

    def get_by_email(self, email: str) -> Optional[User]:
        """Retrieves a user by their email address."""
        stmt = select(self.model).where(self.model.email == email)
        return self.session.scalars(stmt).first()

    # `get_by_id`, `get_all`, `update`, `delete` are inherited from BaseRepository
