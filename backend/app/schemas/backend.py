from typing import List

from pydantic import BaseModel


class GeneratedFile(BaseModel):
    """Represents one generated source file."""

    file_path: str
    language: str
    code: str


class BackendGenerationResponse(BaseModel):
    """Generated backend source files."""

    project_name: str
    files: List[GeneratedFile]