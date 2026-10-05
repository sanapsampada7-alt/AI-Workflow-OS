from typing import List

from pydantic import BaseModel


class RepositoryDefinition(BaseModel):
    """Represents a generated repository class file."""

    file_path: str
    class_name: str
    code: str


class RepositoryGenerationResponse(BaseModel):
    """Collection of repository classes for a project."""

    project_name: str
    repositories: List[RepositoryDefinition]
