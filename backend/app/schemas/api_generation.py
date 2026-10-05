from typing import List

from pydantic import BaseModel


class GeneratedAPI(BaseModel):
    """Represents one generated FastAPI route module."""

    file_path: str
    class_name: str
    code: str


class APIGenerationResponse(BaseModel):
    """Collection of generated API route modules."""

    project_name: str
    apis: List[GeneratedAPI]
