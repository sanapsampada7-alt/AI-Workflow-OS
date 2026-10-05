from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class ArtifactCreate(BaseModel):
    """Create a new AI artifact."""

    project_id: UUID
    artifact_type: str
    content: dict


class ArtifactResponse(BaseModel):
    """AI artifact response."""

    id: UUID
    project_id: UUID
    artifact_type: str
    content: dict
    version: int
    created_at: datetime

    model_config = {
        "from_attributes": True
    }