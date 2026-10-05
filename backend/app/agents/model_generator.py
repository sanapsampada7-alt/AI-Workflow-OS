from app.schemas.model_generation import ModelGenerationResponse
from app.schemas.task import TaskResponse
from app.services.llm_service import LLMService


class ModelGenerator:
    """Generates SQLAlchemy models."""

    def __init__(self):
        self.llm = LLMService()

    def analyze(
        self,
        tasks: TaskResponse,
    ) -> ModelGenerationResponse:

        prompt = f"""
You are a Senior Backend Engineer.

Below is the implementation task list.

{tasks.model_dump_json(indent=2)}

Generate ONLY SQLAlchemy models.

Rules:

Rules:

- Generate SQLAlchemy 2.0 models.
- Use DeclarativeBase.
- Use mapped_column().
- Generate one model per file.
- file_path must be a valid Python project path.
- class_name must be the Python class name.
- code must contain the complete Python source code.
- Return ONLY valid JSON.

Return ONLY JSON.

Schema:

{
  "project_name": "",
  "models": [
    {
      "file_path": "app/models/user.py",
      "class_name": "User",
      "code": ""
    }
  ]
}
"""

        return self.llm.generate_json(
            prompt=prompt,
            schema=ModelGenerationResponse,
        )