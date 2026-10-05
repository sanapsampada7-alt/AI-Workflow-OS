from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.repositories.project_repository import ProjectRepository
from app.services.project_service import ProjectService


def get_project_repository(
    db: Session = Depends(get_db),
) -> ProjectRepository:
    """Create a ProjectRepository instance."""
    return ProjectRepository(db)


def get_project_service(
    repository: ProjectRepository = Depends(get_project_repository),
) -> ProjectService:
    """Create a ProjectService instance."""
    return ProjectService(repository)