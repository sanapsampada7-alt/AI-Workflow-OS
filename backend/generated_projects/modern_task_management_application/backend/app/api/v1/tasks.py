import datetime
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query

# Import schemas
from backend.app.schemas.tasks import TaskCreate, TaskUpdate, TaskResponse

# Import services and dependencies
from backend.app.services.task_service import TaskService
from backend.app.api.deps import get_task_service, get_current_user_id

# Import models for enums
from backend.app.db.models import TaskStatus, TaskPriority

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_new_task(
    task_create: TaskCreate,
    current_user_id: int = Depends(get_current_user_id),
    task_service: TaskService = Depends(get_task_service)
):
    """Creates a new task for the authenticated user."""
    try:
        task = await task_service.create_task(
            user_id=current_user_id,
            title=task_create.title,
            description=task_create.description,
            due_date=task_create.due_date,
            priority_level=task_create.priority_level,
            status=task_create.status
        )
        return task
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[TaskResponse])
async def get_all_user_tasks(
    current_user_id: int = Depends(get_current_user_id),
    project_id: Optional[int] = Query(None, description="Filter tasks by project ID"),
    tag_id: Optional[int] = Query(None, description="Filter tasks by tag ID"),
    status_filter: Optional[TaskStatus] = Query(None, alias="status", description="Filter tasks by status"),
    priority_filter: Optional[TaskPriority] = Query(None, alias="priority_level", description="Filter tasks by priority level"),
    offset: int = 0,
    limit: int = 100,
    task_service: TaskService = Depends(get_task_service)
):
    """Retrieves a list of tasks for the authenticated user, with optional filters and pagination."""
    tasks = await task_service.get_all_tasks(
        user_id=current_user_id,
        project_id=project_id,
        tag_id=tag_id,
        status=status_filter,
        priority_level=priority_filter,
        offset=offset,
        limit=limit
    )
    return tasks

@router.get("/{task_id}", response_model=TaskResponse)
async def get_single_task(
    task_id: int,
    current_user_id: int = Depends(get_current_user_id),
    task_service: TaskService = Depends(get_task_service)
):
    """Retrieves a specific task by its ID, ensuring it belongs to the authenticated user."""
    task = await task_service.get_task_by_id(task_id, current_user_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found or not owned by user")
    return task

@router.patch("/{task_id}", response_model=TaskResponse)
async def update_existing_task(
    task_id: int,
    task_update: TaskUpdate,
    current_user_id: int = Depends(get_current_user_id),
    task_service: TaskService = Depends(get_task_service)
):
    """Updates an existing task's information, ensuring it belongs to the authenticated user."""
    try:
        updated_task = await task_service.update_task(
            task_id=task_id,
            user_id=current_user_id,
            task_data=task_update.model_dump(exclude_unset=True)
        )
        if not updated_task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found or not owned by user")
        return updated_task
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_existing_task(
    task_id: int,
    current_user_id: int = Depends(get_current_user_id),
    task_service: TaskService = Depends(get_task_service)
):
    """Deletes a task by its ID, ensuring it belongs to the authenticated user."""
    deleted_id = await task_service.delete_task(task_id, current_user_id)
    if not deleted_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found or not owned by user")
    return

@router.post("/{task_id}/projects/{project_id}", response_model=TaskResponse)
async def add_project_to_task(
    task_id: int,
    project_id: int,
    current_user_id: int = Depends(get_current_user_id),
    task_service: TaskService = Depends(get_task_service)
):
    """Associates a task with a project, ensuring ownership."""
    try:
        task = await task_service.add_project_to_task(task_id, project_id, current_user_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task or Project not found or not owned by user")
        return task
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/{task_id}/projects/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_project_from_task(
    task_id: int,
    project_id: int,
    current_user_id: int = Depends(get_current_user_id),
    task_service: TaskService = Depends(get_task_service)
):
    """Removes a project association from a task, ensuring ownership."""
    success = await task_service.remove_project_from_task(task_id, project_id, current_user_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task-Project association not found or not owned")
    return

@router.post("/{task_id}/tags/{tag_id}", response_model=TaskResponse)
async def add_tag_to_task(
    task_id: int,
    tag_id: int,
    current_user_id: int = Depends(get_current_user_id),
    task_service: TaskService = Depends(get_task_service)
):
    """Associates a task with a tag, ensuring ownership."""
    try:
        task = await task_service.add_tag_to_task(task_id, tag_id, current_user_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task or Tag not found or not owned by user")
        return task
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/{task_id}/tags/{tag_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_tag_from_task(
    task_id: int,
    tag_id: int,
    current_user_id: int = Depends(get_current_user_id),
    task_service: TaskService = Depends(get_task_service)
):
    """Removes a tag association from a task, ensuring ownership."""
    success = await task_service.remove_tag_from_task(task_id, tag_id, current_user_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task-Tag association not found or not owned")
    return
