from typing import List

from pydantic import BaseModel


class IntentResponse(BaseModel):
    """Structured representation of a user's project intent."""

    project_name: str
    project_type: str
    modules: List[str]
    technologies: List[str]
    priority: str
    estimated_complexity: str