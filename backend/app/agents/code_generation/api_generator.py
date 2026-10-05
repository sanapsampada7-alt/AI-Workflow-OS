from app.schemas.api_generation import APIGenerationResponse
from app.schemas.service_generation import ServiceGenerationResponse
from app.services.llm_service import LLMService


class APIGeneratorAgent:
    """
    Generates FastAPI router modules from generated services.
    """

    def __init__(self):
        self.llm = LLMService()

    def analyze(
        self,
        services: ServiceGenerationResponse,
    ) -> APIGenerationResponse:
        """
        Generate API router classes from service-layer abstractions.
        """

        prompt = f"""
You are a Senior Python Backend Engineer.

The following service layer has already been generated.

{services.model_dump_json(indent=2)}

Generate production-quality FastAPI route modules.

Return ONLY valid JSON.

Schema:

{{
  "project_name": "",
  "apis": [
    {{
      "file_path": "",
      "class_name": "",
      "code": ""
    }}
  ]
}}

Rules:

- Generate FastAPI router modules for the services.
- Use APIRouter.
- Create clear endpoint handlers for CRUD-style operations.
- Delegate business logic to the services rather than embedding it in the routes.
- Use dependency injection and type hints.
- Follow RESTful conventions.
- Generate complete Python files.
- Do NOT generate SQLAlchemy models.
- Do NOT generate repositories.
- Return ONLY valid JSON.
"""

        return self.llm.generate_json(
            prompt=prompt,
            schema=APIGenerationResponse,
        )
