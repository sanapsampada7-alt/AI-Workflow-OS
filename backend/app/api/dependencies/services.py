from fastapi import Depends
from sqlalchemy.orm import Session

from app.api.dependencies.database import get_db
from app.repositories.artifact_repository import ArtifactRepository
from app.repositories.project_repository import ProjectRepository
from app.services.artifact_service import ArtifactService
from app.services.execution_service import ExecutionService
from app.services.project_service import ProjectService


def get_project_repository(
    db: Session = Depends(get_db),
) -> ProjectRepository:
    return ProjectRepository(db)


def get_artifact_repository(
    db: Session = Depends(get_db),
) -> ArtifactRepository:
    return ArtifactRepository(db)


def get_project_service(
    repository: ProjectRepository = Depends(
        get_project_repository
    ),
) -> ProjectService:
    return ProjectService(repository)


def get_artifact_service(
    db: Session = Depends(get_db),
) -> ArtifactService:
    return ArtifactService(db)


def get_execution_service(
    db: Session = Depends(get_db),
) -> ExecutionService:
    return ExecutionService(db)