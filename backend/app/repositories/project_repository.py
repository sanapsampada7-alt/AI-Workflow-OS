from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.project import Project
from app.schemas.project import ProjectCreate


class ProjectRepository:
    """Repository responsible for all Project database operations."""

    def __init__(self, session: Session) -> None:
        """
        Initialize the repository with a SQLAlchemy session.

        Args:
            session: SQLAlchemy database session.
        """
        self.session = session

    def create(self, project: ProjectCreate) -> Project:
        """
        Create a new project in the database.

        Args:
            project: Validated project data.

        Returns:
            The created Project ORM object.
        """
        db_project = Project(
            title=project.title,
            prompt=project.prompt,
        )

        self.session.add(db_project)
        self.session.commit()
        self.session.refresh(db_project)

        return db_project

    def get_by_id(self, project_id: str) -> Optional[Project]:
        """
        Retrieve a project by its ID.

        Args:
            project_id: UUID of the project.

        Returns:
            Project object if found, otherwise None.
        """
        return self.session.get(Project, project_id)

    def get_all(self) -> List[Project]:
        """
        Retrieve all projects.

        Returns:
            List of Project objects.
        """
        return self.session.scalars(select(Project)).all()

    def update(
        self,
        project_id: str,
        title: str | None = None,
        prompt: str | None = None,
    ) -> Optional[Project]:
        """
        Update an existing project.

        Args:
            project_id: UUID of the project.
            title: New title (optional).
            prompt: New prompt (optional).

        Returns:
            Updated Project object if found, otherwise None.
        """
        project = self.get_by_id(project_id)

        if project is None:
            return None

        if title is not None:
            project.title = title

        if prompt is not None:
            project.prompt = prompt

        self.session.commit()
        self.session.refresh(project)

        return project

    def delete(self, project_id: str) -> Optional[Project]:
        """
        Delete a project.

        Args:
            project_id: UUID of the project.

        Returns:
            Deleted Project object if found, otherwise None.
        """
        project = self.get_by_id(project_id)

        if project is None:
            return None

        self.session.delete(project)
        self.session.commit()

        return project