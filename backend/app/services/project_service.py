from typing import List

from app.models.project import Project
from app.repositories.project_repository import ProjectRepository
from app.schemas.project import ProjectCreate


class ProjectService:
    """Service layer for project-related business logic."""

    def __init__(self, repository: ProjectRepository) -> None:
        """
        Initialize the service with a project repository.

        Args:
            repository: ProjectRepository instance for database access.
        """
        self.repository = repository

    def create_project(self, project: ProjectCreate) -> Project:
        """
        Create a new project.

        Args:
            project: Validated ProjectCreate data.

        Returns:
            The created Project object.
        """
        return self.repository.create(project)

    def get_project(self, project_id: str) -> Project:
        """
        Retrieve a project by ID.

        Args:
            project_id: UUID of the project.

        Returns:
            The Project object.

        Raises:
            ValueError: If the project does not exist.
        """
        project = self.repository.get_by_id(project_id)

        if project is None:
            raise ValueError("Project not found")

        return project

    def list_projects(self) -> List[Project]:
        """
        Retrieve all projects.

        Returns:
            List of Project objects.
        """
        return self.repository.get_all()

    def update_project(
        self,
        project_id: str,
        title: str | None = None,
        prompt: str | None = None,
    ) -> Project:
        """
        Update an existing project.

        Args:
            project_id: UUID of the project.
            title: New project title (optional).
            prompt: New project prompt (optional).

        Returns:
            Updated Project object.

        Raises:
            ValueError: If the project does not exist.
        """
        project = self.repository.update(
            project_id=project_id,
            title=title,
            prompt=prompt,
        )

        if project is None:
            raise ValueError("Project not found")

        return project

    def delete_project(self, project_id: str) -> Project:
        """
        Delete a project by ID.

        Args:
            project_id: UUID of the project.

        Returns:
            The deleted Project object.

        Raises:
            ValueError: If the project does not exist.
        """
        project = self.repository.delete(project_id)

        if project is None:
            raise ValueError("Project not found")

        return project