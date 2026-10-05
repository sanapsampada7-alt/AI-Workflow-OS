from app.schemas.repository import RepositoryGenerationResponse
from app.schemas.service_generation import ServiceGenerationResponse
from app.services.llm_service import LLMService


class ServiceGeneratorAgent:
    """
    Generates business service classes from generated repositories.
    """

    def __init__(self):
        self.llm = LLMService()

    def analyze(
        self,
        repositories: RepositoryGenerationResponse,
    ) -> ServiceGenerationResponse:
        """
        Generate service-layer classes from repositories.
        """

        prompt = f"""
You are a Senior Python Backend Engineer.

The following repository layer has already been generated.

{repositories.model_dump_json(indent=2)}

Generate production-quality Service classes.

Return ONLY valid JSON.

Schema:

{{
  "project_name": "",
  "services": [
    {{
      "file_path": "",
      "class_name": "",
      "code": ""
    }}
  ]
}}

Rules:

- Generate one service per repository.
- Use dependency injection.
- Accept repository instances through __init__.
- Keep business logic inside the service.
- Call repository methods for CRUD operations.
- Use Python type hints.
- Follow SOLID principles.
- Generate complete Python files.
- Do NOT generate FastAPI routes.
- Do NOT generate SQLAlchemy models.
- Return ONLY valid JSON.
"""

        return self.llm.generate_json(
            prompt=prompt,
            schema=ServiceGenerationResponse,
        )