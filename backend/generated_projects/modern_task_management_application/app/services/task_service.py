from typing import List, Optional
from datetime import datetime

from app.database.models import Task
from app.repositories.task_repository import TaskRepository


class TaskService:
    """Service layer for managing task-related business logic."""

    def __init__(self, task_repository: TaskRepository):
        self.task_repo = task_repository

    def create_task(
        self, user_id: int, title: str, description: Optional[str] = None,
        due_date: Optional[datetime] = None, urgency: str = "medium",
        status: str = "pending", project_ids: Optional[List[int]] = None,
        category_ids: Optional[List[int]] = None, tag_ids: Optional[List[int]] = None
    ) -> Task:
        """Creates a new task, associating it with projects, categories, and tags."""
        # Business logic for validation (e.g., valid urgency/status values)
        # or ensuring project/category/tag IDs belong to the user.
        return self.task_repo.create(
            user_id=user_id, title=title, description=description, due_date=due_date,
            urgency=urgency, status=status, project_ids=project_ids,
            category_ids=category_ids, tag_ids=tag_ids
        )

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieves a task by its ID with all relationships eagerly loaded."""
        return self.task_repo.get_by_id(task_id)

    def get_all_tasks_for_user(
        self, user_id: int, status: Optional[str] = None, urgency: Optional[str] = None,
        project_id: Optional[int] = None, category_id: Optional[int] = None,
        tag_id: Optional[int] = None, offset: int = 0, limit: int = 100
    ) -> List[Task]:
        """Retrieves all tasks for a specific user, with optional filters and pagination.
        Related projects, categories, and tags are eagerly loaded.
        """
        # Business logic for filtering, e.g., validating filter parameters.
        return self.task_repo.get_all(
            user_id=user_id, status=status, urgency=urgency, project_id=project_id,
            category_id=category_id, tag_id=tag_id, offset=offset, limit=limit
        )

    def update_task(
        self, task_id: int, project_ids: Optional[List[int]] = None,
        category_ids: Optional[List[int]] = None, tag_ids: Optional[List[int]] = None,
        **kwargs
    ) -> Optional[Task]:
        """Updates an existing task, including its associations with projects, categories, and tags.
        If `_ids` lists are provided, they will replace existing associations.
        """
        # Business logic for validation of updates, e.g., task status transitions.
        return self.task_repo.update(
            task_id=task_id, project_ids=project_ids, category_ids=category_ids,
            tag_ids=tag_ids, **kwargs
        )

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by its ID."""
        return self.task_repo.delete(task_id)
