from typing import List, Optional
from datetime import datetime

from app.database.models import Notification
from app.repositories.notification_repository import NotificationRepository


class NotificationService:
    """Service layer for managing notification-related business logic."""

    def __init__(self, notification_repository: NotificationRepository):
        self.notification_repo = notification_repository

    def create_notification(
        self, user_id: int, type: str, scheduled_at: datetime, message: str,
        task_id: Optional[int] = None, status: str = "pending"
    ) -> Notification:
        """Creates a new notification."""
        # Business logic, e.g., validating notification type or task_id ownership.
        return self.notification_repo.create(
            user_id=user_id, task_id=task_id, type=type, status=status,
            scheduled_at=scheduled_at, message=message
        )

    def get_notification_by_id(self, notification_id: int) -> Optional[Notification]:
        """Retrieves a notification by its ID with related user and task eagerly loaded."""
        return self.notification_repo.get_by_id(notification_id)

    def get_all_notifications_for_user(
        self, user_id: int, status: Optional[str] = None, type: Optional[str] = None,
        offset: int = 0, limit: int = 100
    ) -> List[Notification]:
        """Retrieves all notifications for a specific user, with optional filters and pagination.
        Related task and user are eagerly loaded.
        """
        # Business logic for filtering, e.g., only show notifications for a specific period.
        return self.notification_repo.get_all(
            user_id=user_id, status=status, type=type, offset=offset, limit=limit
        )

    def update_notification(self, notification_id: int, **kwargs) -> Optional[Notification]:
        """Updates an existing notification by its ID."""
        # Business logic for update, e.g., preventing update of 'scheduled_at' if notification is 'sent'.
        return self.notification_repo.update(notification_id, **kwargs)

    def delete_notification(self, notification_id: int) -> bool:
        """Deletes a notification by its ID."""
        return self.notification_repo.delete(notification_id)
