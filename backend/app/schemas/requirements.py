from typing import List

from pydantic import BaseModel


class RequirementsResponse(BaseModel):
    """Structured software requirements."""

    functional_requirements: List[str]

    non_functional_requirements: List[str]

    constraints: List[str]