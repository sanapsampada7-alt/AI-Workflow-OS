from app.schemas.repository import RepositoryGenerationResponse
from app.schemas.model_generation import ModelGenerationResponse
from app.services.llm_service import LLMService


class RepositoryGeneratorAgent:
    """Generate repository classes from generated models."""

    def __init__(self):
        self.llm = LLMService()

    def analyze(self, models: ModelGenerationResponse) -> RepositoryGenerationResponse:
        prompt = f"""
You are a senior Python backend engineer.

The following SQLAlchemy models were generated:

{models.model_dump_json(indent=2)}

Generate production-ready repository classes following the repository pattern.
Return ONLY valid JSON.

Schema:
{{
  "project_name": "",
  "repositories": [
    {{
      "file_path": "",
      "class_name": "",
      "code": ""
    }}
  ]
}}

Rules:
- Use SQLAlchemy 2.0 sessions.
- Provide create/get_by_id/get_all/update/delete methods where appropriate.
- Return full Python code.
- Return ONLY JSON.
"""

        return self.llm.generate_json(
            prompt=prompt,
            schema=RepositoryGenerationResponse,
        )
