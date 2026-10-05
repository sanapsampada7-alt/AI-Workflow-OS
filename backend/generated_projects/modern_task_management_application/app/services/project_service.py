from typing import List, Optional

from app.database.models import Project
from app.repositories.project_repository import ProjectRepository


class ProjectService:
    """Service layer for managing project-related business logic."""

    def __init__(self, project_repository: ProjectRepository):
        self.project_repo = project_repository

    def create_project(self, name: str, user_id: int, description: Optional[str] = None) -> Project:
        """Creates a new project for a given user."""
        # Additional business logic can be added here, e.g., validation or checks
        # if a user can create more projects.
        return self.project_repo.create(name=name, user_id=user_id, description=description)

    def get_project_by_id(self, project_id: int) -> Optional[Project]:
        """Retrieves a project by its ID."""
        return self.project_repo.get_by_id(project_id)

    def get_all_projects_for_user(
        self, user_id: int, offset: int = 0, limit: int = 100
    ) -> List[Project]:
        """Retrieves all projects belonging to a specific user with pagination."""
        return self.project_repo.get_all(user_id=user_id, offset=offset, limit=limit)

    def update_project(self, project_id: int, **kwargs) -> Optional[Project]:
        """Updates an existing project by its ID."""
        # Business logic for update, e.g., checking if the updating user owns the project
        # (this would require passing user_id to the service method)
        return self.project_repo.update(project_id, **kwargs)

    def delete_project(self, project_id: int) -> bool:
        """Deletes a project by its ID."""
        # Business logic for delete, e.g., checking if the user owns the project
        return self.project_repo.delete(project_id)
