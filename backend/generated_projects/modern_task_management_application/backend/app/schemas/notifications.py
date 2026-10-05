import datetime
from typing import Optional, List
from pydantic import BaseModel, Field

from backend.app.db.models import NotificationStatus, NotificationMethod

class NotificationBase(BaseModel):
    message: str = Field(..., min_length=1, max_length=500)
    trigger_time: datetime.datetime
    method: NotificationMethod = NotificationMethod.EMAIL
    task_id: Optional[int] = None

class NotificationCreate(NotificationBase):
    pass

class NotificationUpdate(NotificationBase):
    message: Optional[str] = Field(None, min_length=1, max_length=500)
    trigger_time: Optional[datetime.datetime] = None
    method: Optional[NotificationMethod] = None
    status: Optional[NotificationStatus] = None # Allow updating status, e.g., to 'read'
    task_id: Optional[int] = None # Allow associating with a different task or disassociating

class NotificationResponse(NotificationBase):
    id: int
    user_id: int
    status: NotificationStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime

    class Config:
        from_attributes = True
