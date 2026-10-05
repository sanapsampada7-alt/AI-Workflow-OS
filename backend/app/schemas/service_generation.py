from typing import List

from pydantic import BaseModel


class GeneratedService(BaseModel):
    """
    Represents one generated service class.
    """

    file_path: str
    class_name: str
    code: str


class ServiceGenerationResponse(BaseModel):
    """
    Collection of generated service classes.
    """

    project_name: str
    services: List[GeneratedService]