from app.schemas.architecture import ArchitectureResponse
from app.schemas.workflow import WorkflowResponse
from app.services.llm_service import LLMService


class WorkflowAgent:
    """Creates an implementation workflow."""

    def __init__(self):
        self.llm = LLMService()

    def analyze(
    self,
    architecture: ArchitectureResponse,
) -> WorkflowResponse:
     prompt = f"""
You are a Senior Software Engineering Manager.

The following architecture has already been designed.

{architecture.model_dump_json(indent=2)}

Your job is to produce an implementation roadmap.

Return ONLY valid JSON.

Schema:

{{
  "project_name": "",
  "total_phases": 0,
  "estimated_total_hours": 0,
  "phases": [
    {{
      "id": 1,
      "name": "",
      "objective": "",
      "tasks": [
        {{
          "id": 1,
          "name": "",
          "description": "",
          "estimated_hours": 8,
          "priority": "High"
        }}
      ]
    }}
  ]
}}

Rules:

- Break the project into implementation phases.
- Every phase should contain multiple development tasks.
- Order phases logically.
- Estimate realistic effort.
- Priority must be High, Medium or Low.

IMPORTANT ID RULES:

- Phase IDs MUST be integers only.
- Task IDs MUST be integers only.
- NEVER use decimal IDs such as 1.1, 1.2, 2.3.
- Assign task IDs sequentially across the entire project.
- Example:
  Phase 1 tasks → 1, 2, 3, 4
  Phase 2 tasks → 5, 6, 7, 8
  Phase 3 tasks → 9, 10, 11, 12
- Every task ID must be globally unique.

Return ONLY valid JSON.
"""

     return self.llm.generate_json(
        prompt=prompt,
        schema=WorkflowResponse,
    )