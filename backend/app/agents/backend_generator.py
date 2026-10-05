from app.schemas.backend import BackendGenerationResponse
from app.schemas.task import TaskResponse
from app.services.llm_service import LLMService


class BackendGenerator:
    """Generates backend source code."""

    def __init__(self):
        self.llm = LLMService()

    def analyze(
        self,
        tasks: TaskResponse,
    ) -> BackendGenerationResponse:

        prompt = f"""
You are a Senior FastAPI Software Engineer.

Below is the implementation task plan.

{tasks.model_dump_json(indent=2)}

Generate ONLY the backend source files.

Rules:

- Generate only Python backend files.
- Use FastAPI.
- Use SQLAlchemy.
- Use Pydantic v2.
- Use dependency injection where appropriate.
- Return ONLY JSON.

Schema:

{{
  "project_name":"",
  "files":[
    {{
      "file_path":"",
      "language":"python",
      "code":""
    }}
  ]
}}
"""

        return self.llm.generate_json(
            prompt=prompt,
            schema=BackendGenerationResponse,
        )