from typing import List

from pydantic import BaseModel


class DevelopmentTask(BaseModel):
    """Represents a single implementation task."""

    id: int
    title: str
    description: str
    file_path: str
    estimated_hours: int
    priority: str
    dependencies: List[int]


class DevelopmentPhase(BaseModel):
    """Represents one implementation phase."""

    id: int
    name: str
    tasks: List[DevelopmentTask]


class TaskResponse(BaseModel):
    """Complete implementation task plan."""

    project_name: str
    total_tasks: int
    phases: List[DevelopmentPhase]