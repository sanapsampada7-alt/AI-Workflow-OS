from typing import Optional
from uuid import UUID

from pydantic import BaseModel

from app.schemas.api_generation import APIGenerationResponse
from app.schemas.architecture import ArchitectureResponse
from app.schemas.intent import IntentResponse
from app.schemas.model_generation import ModelGenerationResponse
from app.schemas.repository import RepositoryGenerationResponse
from app.schemas.requirements import RequirementsResponse
from app.schemas.service_generation import ServiceGenerationResponse
from app.schemas.task import TaskResponse
from app.schemas.workflow import WorkflowResponse


class ProjectContext(BaseModel):
    """Holds the current execution state of a project."""

    project_id: UUID
    prompt: str

    intent: Optional[IntentResponse] = None
    requirements: Optional[RequirementsResponse] = None
    architecture: Optional[ArchitectureResponse] = None
    workflow: Optional[WorkflowResponse] = None
    tasks: Optional[TaskResponse] = None
    models: Optional[ModelGenerationResponse] = None
    repositories: Optional[RepositoryGenerationResponse] = None
    services: Optional[ServiceGenerationResponse] = None
    apis: Optional[APIGenerationResponse] = None