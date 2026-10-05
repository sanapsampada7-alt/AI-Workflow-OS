from typing import List, Optional
from passlib.context import CryptContext

from app.database.models import User
from app.repositories.user_repository import UserRepository

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


class UserService:
    """Service layer for managing user-related business logic."""

    def __init__(self, user_repository: UserRepository):
        self.user_repo = user_repository

    def create_user(
        self, email: str, password: str, first_name: Optional[str] = None,
        last_name: Optional[str] = None, is_active: bool = True
    ) -> User:
        """Creates a new user with a hashed password. Raises ValueError if email already exists."""
        if self.user_repo.get_by_email(email):
            # In a real application, you might raise a custom HTTPException or a specific business error.
            raise ValueError(f"User with email '{email}' already exists.")

        hashed_password = get_password_hash(password)
        return self.user_repo.create(
            email=email,
            hashed_password=hashed_password,
            first_name=first_name,
            last_name=last_name,
            is_active=is_active
        )

    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """Retrieves a user by their ID."""
        return self.user_repo.get_by_id(user_id)

    def get_user_by_email(self, email: str) -> Optional[User]:
        """Retrieves a user by their email address."""
        return self.user_repo.get_by_email(email)

    def get_all_users(self, offset: int = 0, limit: int = 100) -> List[User]:
        """Retrieves a paginated list of all users."""
        return self.user_repo.get_all(offset=offset, limit=limit)

    def update_user(self, user_id: int, **kwargs) -> Optional[User]:
        """Updates an existing user. Can include email, first_name, last_name, is_active, etc.
        Password updates should be handled separately to ensure hashing.
        """
        if 'password' in kwargs:
            kwargs['hashed_password'] = get_password_hash(kwargs.pop('password'))
            
        return self.user_repo.update(user_id, **kwargs)

    def delete_user(self, user_id: int) -> bool:
        """Deletes a user by their ID."""
        return self.user_repo.delete(user_id)
