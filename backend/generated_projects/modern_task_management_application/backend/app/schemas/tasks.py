import datetime
from typing import Optional, List
from pydantic import BaseModel, Field

from backend.app.db.models import TaskStatus, TaskPriority

class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    due_date: Optional[datetime.datetime] = None
    priority_level: TaskPriority = TaskPriority.MEDIUM
    status: TaskStatus = TaskStatus.OPEN

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    due_date: Optional[datetime.datetime] = None
    priority_level: Optional[TaskPriority] = None
    status: Optional[TaskStatus] = None
    # We don't allow direct update of user_id or id here

class TaskResponse(TaskBase):
    id: int
    user_id: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    project_id: Optional[int] = None # Assuming a direct foreign key for simplicity, if not, it would be a relationship list
    # Placeholder for relationships if desired in response, e.g., tags: List['TagResponse']

    class Config:
        from_attributes = True

# Forward references for relationships if needed
# from backend.app.schemas.projects import ProjectResponse
# from backend.app.schemas.tags import TagResponse
# TaskResponse.update_forward_refs()
