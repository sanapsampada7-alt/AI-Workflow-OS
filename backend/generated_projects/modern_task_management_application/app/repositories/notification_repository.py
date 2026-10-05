from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import select, func

from app.database.models import Notification
from app.repositories.base_repository import BaseRepository

class NotificationRepository(BaseRepository):
    """Repository for managing Notification data."""

    def __init__(self, session: Session):
        super().__init__(session, Notification)

    def create(self, user_id: int, type: str, scheduled_at: datetime, message: str,
               task_id: Optional[int] = None, status: str = "pending") -> Notification:
        """Creates a new notification."""
        return super().create(
            user_id=user_id,
            task_id=task_id,
            type=type,
            status=status,
            scheduled_at=scheduled_at,
            message=message
        )

    def get_all(self, user_id: int, status: Optional[str] = None, type: Optional[str] = None,
                offset: int = 0, limit: int = 100) -> List[Notification]:
        """Retrieves all notifications for a specific user, with optional filters and pagination.
        Related task and user are eagerly loaded.
        """
        stmt = select(self.model).where(self.model.user_id == user_id)

        if status:
            stmt = stmt.where(self.model.status == status)
        if type:
            stmt = stmt.where(self.model.type == type)

        # Eagerly load relationships
        stmt = stmt.options(selectinload(self.model.user), selectinload(self.model.task))

        stmt = stmt.offset(offset).limit(limit)
        return self.session.scalars(stmt).all()

    # `get_by_id`, `update`, `delete` are inherited from BaseRepository
