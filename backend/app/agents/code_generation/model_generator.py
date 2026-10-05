from app.schemas.model_generation import ModelGenerationResponse
from app.schemas.task import TaskResponse
from app.services.llm_service import LLMService


class ModelGeneratorAgent:
    """
    Generates SQLAlchemy models from implementation tasks.
    """

    def __init__(self):
        self.llm = LLMService()

    def analyze(
        self,
        tasks: TaskResponse,
    ) -> ModelGenerationResponse:

        prompt = f"""
You are a Senior Python Backend Engineer.

The following implementation plan already exists.

{tasks.model_dump_json(indent=2)}

Generate SQLAlchemy ORM models.

Return ONLY valid JSON.

Schema:

{{
  "project_name": "",
  "models": [
    {{
      "file_path": "",
      "class_name": "",
      "code": ""
    }}
  ]
}}

Rules:

- Generate SQLAlchemy 2.0 models.
- Use DeclarativeBase.
- Use mapped_column().
- Include relationships if required.
- Output full Python code.
- Return ONLY JSON.
"""

        return self.llm.generate_json(
            prompt=prompt,
            schema=ModelGenerationResponse,
        )