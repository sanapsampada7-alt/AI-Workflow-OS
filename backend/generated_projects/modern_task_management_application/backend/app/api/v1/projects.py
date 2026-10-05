from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status

# Import schemas
from backend.app.schemas.projects import ProjectCreate, ProjectUpdate, ProjectResponse

# Import services and dependencies
from backend.app.services.project_service import ProjectService
from backend.app.api.deps import get_project_service, get_current_user_id

router = APIRouter(prefix="/projects", tags=["Projects"])

@router.post("/", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_new_project(
    project_create: ProjectCreate,
    current_user_id: int = Depends(get_current_user_id),
    project_service: ProjectService = Depends(get_project_service)
):
    """Creates a new project for the authenticated user."""
    try:
        project = await project_service.create_project(current_user_id, project_create.name, project_create.description)
        return project
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[ProjectResponse])
async def get_all_user_projects(
    current_user_id: int = Depends(get_current_user_id),
    offset: int = 0,
    limit: int = 100,
    project_service: ProjectService = Depends(get_project_service)
):
    """Retrieves a list of all projects for the authenticated user with pagination."""
    projects = await project_service.get_all_projects(current_user_id, offset, limit)
    return projects

@router.get("/{project_id}", response_model=ProjectResponse)
async def get_single_project(
    project_id: int,
    current_user_id: int = Depends(get_current_user_id),
    project_service: ProjectService = Depends(get_project_service)
):
    """Retrieves a project by its ID, ensuring it belongs to the authenticated user."""
    project = await project_service.get_project_by_id(project_id, current_user_id)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found or not owned by user")
    return project

@router.patch("/{project_id}", response_model=ProjectResponse)
async def update_existing_project(
    project_id: int,
    project_update: ProjectUpdate,
    current_user_id: int = Depends(get_current_user_id),
    project_service: ProjectService = Depends(get_project_service)
):
    """Updates an existing project's information, ensuring it belongs to the authenticated user."""
    try:
        updated_project = await project_service.update_project(
            project_id=project_id,
            user_id=current_user_id,
            project_data=project_update.model_dump(exclude_unset=True)
        )
        if not updated_project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found or not owned by user")
        return updated_project
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_existing_project(
    project_id: int,
    current_user_id: int = Depends(get_current_user_id),
    project_service: ProjectService = Depends(get_project_service)
):
    """Deletes a project by its ID, ensuring it belongs to the authenticated user."""
    deleted_id = await project_service.delete_project(project_id, current_user_id)
    if not deleted_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found or not owned by user")
    return
