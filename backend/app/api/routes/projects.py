from fastapi import APIRouter, Depends, HTTPException, status

from app.api.dependencies import get_project_service
from app.schemas.project import ProjectCreate, ProjectResponse
from app.services.project_service import ProjectService

router = APIRouter(
    prefix="/api/v1/projects",
    tags=["Projects"],
)


@router.post(
    "/",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_project(
    project_data: ProjectCreate,
    service: ProjectService = Depends(get_project_service),
):
    project = service.create_project(project_data)
    return ProjectResponse.model_validate(project)


@router.get(
    "/",
    response_model=list[ProjectResponse],
)
def list_projects(
    service: ProjectService = Depends(get_project_service),
):
    projects = service.list_projects()
    return [ProjectResponse.model_validate(p) for p in projects]


@router.get(
    "/{project_id}",
    response_model=ProjectResponse,
)
def get_project(
    project_id: str,
    service: ProjectService = Depends(get_project_service),
):
    try:
        project = service.get_project(project_id)
        return ProjectResponse.model_validate(project)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )


@router.delete(
    "/{project_id}",
    response_model=ProjectResponse,
)
def delete_project(
    project_id: str,
    service: ProjectService = Depends(get_project_service),
):
    try:
        project = service.delete_project(project_id)
        return ProjectResponse.model_validate(project)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )