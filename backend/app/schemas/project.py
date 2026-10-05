from datetime import datetime
from pydantic import ConfigDict
from pydantic import BaseModel, Field


class ProjectCreate(BaseModel):
    """Schema used when creating a new project."""

    title: str = Field(
        ..., 
        min_length=3,
        max_length=255,
        description="Human-readable title for the project.",
    )
    prompt: str = Field(
        ..., 
        min_length=10,
        description="Prompt text submitted for the project.",
    )


from pydantic import BaseModel, ConfigDict

class ProjectResponse(BaseModel):
    id: str
    title: str
    prompt: str
    status: str
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )