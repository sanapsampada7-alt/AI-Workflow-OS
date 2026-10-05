import datetime
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query

# Import schemas
from backend.app.schemas.notifications import NotificationCreate, NotificationUpdate, NotificationResponse

# Import services and dependencies
from backend.app.services.notification_service import NotificationService
from backend.app.api.deps import get_notification_service, get_current_user_id

# Import models for enums
from backend.app.db.models import NotificationStatus, NotificationMethod

router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.post("/", response_model=NotificationResponse, status_code=status.HTTP_201_CREATED)
async def create_new_notification(
    notification_create: NotificationCreate,
    current_user_id: int = Depends(get_current_user_id),
    notification_service: NotificationService = Depends(get_notification_service)
):
    """Creates a new notification for the authenticated user, with optional task association."""
    try:
        notification = await notification_service.create_notification(
            user_id=current_user_id,
            message=notification_create.message,
            trigger_time=notification_create.trigger_time,
            method=notification_create.method,
            task_id=notification_create.task_id
        )
        return notification
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[NotificationResponse])
async def get_all_user_notifications(
    current_user_id: int = Depends(get_current_user_id),
    task_id: Optional[int] = Query(None, description="Filter notifications by associated task ID"),
    status_filter: Optional[NotificationStatus] = Query(None, alias="status", description="Filter notifications by status"),
    method_filter: Optional[NotificationMethod] = Query(None, alias="method", description="Filter notifications by method"),
    offset: int = 0,
    limit: int = 100,
    notification_service: NotificationService = Depends(get_notification_service)
):
    """Retrieves a list of notifications for the authenticated user, with optional filtering and pagination."""
    notifications = await notification_service.get_all_notifications(
        user_id=current_user_id,
        task_id=task_id,
        status=status_filter,
        method=method_filter,
        offset=offset,
        limit=limit
    )
    return notifications

@router.get("/{notification_id}", response_model=NotificationResponse)
async def get_single_notification(
    notification_id: int,
    current_user_id: int = Depends(get_current_user_id),
    notification_service: NotificationService = Depends(get_notification_service)
):
    """Retrieves a specific notification by its ID, ensuring it belongs to the authenticated user."""
    notification = await notification_service.get_notification_by_id(notification_id, current_user_id)
    if not notification:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Notification not found or not owned by user")
    return notification

@router.patch("/{notification_id}", response_model=NotificationResponse)
async def update_existing_notification(
    notification_id: int,
    notification_update: NotificationUpdate,
    current_user_id: int = Depends(get_current_user_id),
    notification_service: NotificationService = Depends(get_notification_service)
):
    """Updates an existing notification's information, ensuring it belongs to the authenticated user."""
    try:
        updated_notification = await notification_service.update_notification(
            notification_id=notification_id,
            user_id=current_user_id,
            notification_data=notification_update.model_dump(exclude_unset=True)
        )
        if not updated_notification:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Notification not found or not owned by user")
        return updated_notification
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/{notification_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_existing_notification(
    notification_id: int,
    current_user_id: int = Depends(get_current_user_id),
    notification_service: NotificationService = Depends(get_notification_service)
):
    """Deletes a notification by its ID, ensuring it belongs to the authenticated user."""
    deleted_id = await notification_service.delete_notification(notification_id, current_user_id)
    if not deleted_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Notification not found or not owned by user")
    return
