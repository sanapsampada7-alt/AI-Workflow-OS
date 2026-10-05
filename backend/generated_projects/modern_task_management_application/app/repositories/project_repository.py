from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database.models import Project
from app.repositories.base_repository import BaseRepository

class ProjectRepository(BaseRepository):
    """Repository for managing Project data."""

    def __init__(self, session: Session):
        super().__init__(session, Project)

    def create(self, name: str, user_id: int, description: Optional[str] = None) -> Project:
        """Creates a new project for a given user."""
        return super().create(
            name=name,
            user_id=user_id,
            description=description
        )

    def get_all(self, user_id: int, offset: int = 0, limit: int = 100) -> List[Project]:
        """Retrieves all projects for a specific user with pagination."""
        stmt = select(self.model).where(self.model.user_id == user_id).offset(offset).limit(limit)
        return self.session.scalars(stmt).all()

    # `get_by_id`, `update`, `delete` are inherited from BaseRepository
