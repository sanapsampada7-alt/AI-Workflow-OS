from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status

# Import schemas
from backend.app.schemas.tags import TagCreate, TagUpdate, TagResponse

# Import services and dependencies
from backend.app.services.tag_service import TagService
from backend.app.api.deps import get_tag_service, get_current_user_id

router = APIRouter(prefix="/tags", tags=["Tags"])

@router.post("/", response_model=TagResponse, status_code=status.HTTP_201_CREATED)
async def create_new_tag(
    tag_create: TagCreate,
    current_user_id: int = Depends(get_current_user_id),
    tag_service: TagService = Depends(get_tag_service)
):
    """Creates a new tag for the authenticated user."""
    try:
        tag = await tag_service.create_tag(current_user_id, tag_create.name, tag_create.description)
        return tag
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[TagResponse])
async def get_all_user_tags(
    current_user_id: int = Depends(get_current_user_id),
    offset: int = 0,
    limit: int = 100,
    tag_service: TagService = Depends(get_tag_service)
):
    """Retrieves a list of all tags for the authenticated user with pagination."""
    tags = await tag_service.get_all_tags(current_user_id, offset, limit)
    return tags

@router.get("/{tag_id}", response_model=TagResponse)
async def get_single_tag(
    tag_id: int,
    current_user_id: int = Depends(get_current_user_id),
    tag_service: TagService = Depends(get_tag_service)
):
    """Retrieves a tag by its ID, ensuring it belongs to the authenticated user."""
    tag = await tag_service.get_tag_by_id(tag_id, current_user_id)
    if not tag:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tag not found or not owned by user")
    return tag

@router.patch("/{tag_id}", response_model=TagResponse)
async def update_existing_tag(
    tag_id: int,
    tag_update: TagUpdate,
    current_user_id: int = Depends(get_current_user_id),
    tag_service: TagService = Depends(get_tag_service)
):
    """Updates an existing tag's information, ensuring it belongs to the authenticated user."""
    try:
        updated_tag = await tag_service.update_tag(
            tag_id=tag_id,
            user_id=current_user_id,
            tag_data=tag_update.model_dump(exclude_unset=True)
        )
        if not updated_tag:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tag not found or not owned by user")
        return updated_tag
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/{tag_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_existing_tag(
    tag_id: int,
    current_user_id: int = Depends(get_current_user_id),
    tag_service: TagService = Depends(get_tag_service)
):
    """Deletes a tag by its ID, ensuring it belongs to the authenticated user."""
    deleted_id = await tag_service.delete_tag(tag_id, current_user_id)
    if not deleted_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tag not found or not owned by user")
    return
