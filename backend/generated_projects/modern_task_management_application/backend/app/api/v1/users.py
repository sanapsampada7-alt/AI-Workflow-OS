from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status

# Import schemas
from backend.app.schemas.users import UserCreate, UserUpdate, UserResponse

# Import services and dependencies
from backend.app.services.user_service import UserService
from backend.app.api.deps import get_user_service, get_current_user, get_current_user_id

# Import models for type hinting
from backend.app.db.models import User as DBUser # Alias to avoid name conflict with schemas

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_new_user(
    user_create: UserCreate,
    user_service: UserService = Depends(get_user_service)
):
    try:
        user = await user_service.create_user(user_create.email, user_create.hashed_password, user_create.name)
        return user
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/me", response_model=UserResponse)
async def read_users_me(
    current_user: DBUser = Depends(get_current_user)
):
    """Get current authenticated user's details."""
    return current_user

@router.patch("/me", response_model=UserResponse)
async def update_current_user(
    user_update: UserUpdate,
    current_user_id: int = Depends(get_current_user_id),
    user_service: UserService = Depends(get_user_service)
):
    """Update current authenticated user's details."""
    try:
        updated_user = await user_service.update_user(current_user_id, user_update.model_dump(exclude_unset=True))
        if not updated_user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return updated_user
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
async def delete_current_user(
    current_user_id: int = Depends(get_current_user_id),
    user_service: UserService = Depends(get_user_service)
):
    """Delete current authenticated user."""
    deleted_id = await user_service.delete_user(current_user_id)
    if not deleted_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return

# Admin-only endpoints (requires specific roles/permissions in a real app)
@router.get("/{user_id}", response_model=UserResponse)
async def get_user_by_id(
    user_id: int,
    user_service: UserService = Depends(get_user_service),
    current_user: DBUser = Depends(get_current_user) # Add role-based access if this is admin-only
):
    """Retrieve a user by their ID (e.g., for admin or specific use cases)."""
    # For this example, we'll allow an authenticated user to view any user. 
    # In a real app, this might be restricted to admins or only allow 'me'.
    user = await user_service.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

@router.get("/", response_model=List[UserResponse])
async def get_all_users(
    offset: int = 0,
    limit: int = 100,
    user_service: UserService = Depends(get_user_service),
    current_user: DBUser = Depends(get_current_user) # Add role-based access if this is admin-only
):
    """Retrieve a list of all users (e.g., for admin)."""
    # This endpoint is typically restricted to administrators.
    # For simplicity, we assume any authenticated user can access it for now.
    users = await user_service.get_all_users(offset, limit)
    return users
