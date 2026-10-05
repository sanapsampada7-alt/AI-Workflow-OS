from typing import List

from pydantic import BaseModel


class WorkflowTask(BaseModel):
    """Represents a single development task."""

    id: int
    name: str
    description: str
    estimated_hours: int
    priority: str


class WorkflowPhase(BaseModel):
    """Represents a development phase."""

    id: int
    name: str
    objective: str
    tasks: List[WorkflowTask]


class WorkflowResponse(BaseModel):
    """Complete project workflow."""

    project_name: str
    total_phases: int
    estimated_total_hours: int
    phases: List[WorkflowPhase]