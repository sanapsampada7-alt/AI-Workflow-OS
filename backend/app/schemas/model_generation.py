from typing import List

from pydantic import BaseModel, model_validator


class GeneratedModel(BaseModel):
    """Represents one generated SQLAlchemy model."""

    file_path: str
    class_name: str
    code: str

    @model_validator(mode="before")
    @classmethod
    def normalize_payload(cls, data: object) -> object:
        if not isinstance(data, dict):
            return data

        normalized = dict(data)
        if "file_path" not in normalized and "filename" in normalized:
            normalized["file_path"] = normalized.pop("filename")
        if "class_name" not in normalized and "name" in normalized:
            normalized["class_name"] = normalized.pop("name")

        return normalized


class ModelGenerationResponse(BaseModel):
    """Collection of generated models."""

    project_name: str
    models: List[GeneratedModel]