from typing import AsyncGenerator
from fastapi import Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

# Import database session and models
from backend.app.db.database import get_async_session
from backend.app.db.models import User

# Import repositories
from backend.app.db.repositories import (
    UserRepository,
    TaskRepository,
    ProjectRepository,
    TagRepository,
    NotificationRepository
)

# Import services
from backend.app.services.user_service import UserService
from backend.app.services.task_service import TaskService
from backend.app.services.project_service import ProjectService
from backend.app.services.tag_service import TagService
from backend.app.services.notification_service import NotificationService

# --- Database Session Dependency ---
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with get_async_session() as session:
        yield session

# --- Security Dependencies ---
# Placeholder for a real authentication dependency.
# In a real app, this would validate JWT tokens, fetch the user from DB, etc.
# For now, it's mocked to return a User object with a given ID.
async def get_current_user_id() -> int:
    # This is a placeholder. In a real application, you would implement
    # proper authentication (e.g., JWT token verification).
    # For demonstration, we'll assume a user with ID 1 is always authenticated.
    # raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
    return 1 # Mock user ID

async def get_current_user(user_id: int = Depends(get_current_user_id)) -> User:
    # In a real app, this would fetch the actual User object from the DB
    # using the user_id obtained from the authentication token.
    # For this exercise, we'll create a dummy User object.
    from datetime import datetime
    return User(id=user_id, email=f'user{user_id}@example.com', hashed_password='fakehash', created_at=datetime.utcnow(), updated_at=datetime.utcnow())


# --- Repository Dependencies ---
def get_user_repository(session: AsyncSession = Depends(get_db)) -> UserRepository:
    return UserRepository(session)

def get_task_repository(session: AsyncSession = Depends(get_db)) -> TaskRepository:
    return TaskRepository(session)

def get_project_repository(session: AsyncSession = Depends(get_db)) -> ProjectRepository:
    return ProjectRepository(session)

def get_tag_repository(session: AsyncSession = Depends(get_db)) -> TagRepository:
    return TagRepository(session)

def get_notification_repository(session: AsyncSession = Depends(get_db)) -> NotificationRepository:
    return NotificationRepository(session)

# --- Service Dependencies ---
def get_user_service(user_repo: UserRepository = Depends(get_user_repository)) -> UserService:
    return UserService(user_repo)

def get_task_service(
    task_repo: TaskRepository = Depends(get_task_repository),
    project_repo: ProjectRepository = Depends(get_project_repository),
    tag_repo: TagRepository = Depends(get_tag_repository)
) -> TaskService:
    return TaskService(task_repo, project_repo, tag_repo)

def get_project_service(project_repo: ProjectRepository = Depends(get_project_repository)) -> ProjectService:
    return ProjectService(project_repo)

def get_tag_service(tag_repo: TagRepository = Depends(get_tag_repository)) -> TagService:
    return TagService(tag_repo)

def get_notification_service(
    notification_repo: NotificationRepository = Depends(get_notification_repository),
    task_repo: TaskRepository = Depends(get_task_repository)
) -> NotificationService:
    return NotificationService(notification_repo, task_repo)
