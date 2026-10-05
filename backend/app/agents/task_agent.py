from app.schemas.task import TaskResponse
from app.schemas.workflow import WorkflowResponse
from app.services.llm_service import LLMService


class TaskAgent:
    """Generate implementation tasks from the workflow."""

    def __init__(self):
        self.llm = LLMService()

    def analyze(
        self,
        workflow: WorkflowResponse,
    ) -> TaskResponse:

        prompt = f"""
You are a Senior Software Architect and Tech Lead.

The following workflow has already been planned:

{workflow.model_dump_json(indent=2)}

Generate a detailed implementation task list.

Return ONLY valid JSON.

Use EXACTLY this schema:

{{
  "project_name": "",
  "total_tasks": 0,
  "phases": [
    {{
      "id": 1,
      "name": "",
      "tasks": [
        {{
          "id": 1,
          "title": "",
          "description": "",
          "file_path": "",
          "estimated_hours": 4,
          "priority": "High",
          "dependencies": []
        }}
      ]
    }}
  ]
}}

Rules:

- Every task must correspond to ONE implementation step.
- Include realistic file paths.
- Use Python/FastAPI project structure.
- Priority must be High, Medium or Low.
- dependencies should contain task IDs that must be completed first.
- Return ONLY JSON.
"""

        return self.llm.generate_json(
            prompt=prompt,
            schema=TaskResponse,
        )