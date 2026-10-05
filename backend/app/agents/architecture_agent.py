from app.schemas.architecture import ArchitectureResponse
from app.schemas.requirements import RequirementsResponse
from app.services.llm_service import LLMService


class ArchitectureAgent:
    """Generate a complete software architecture."""

    def __init__(self):
        self.llm = LLMService()

    def analyze(
        self,
        requirements: RequirementsResponse,
    ) -> ArchitectureResponse:
        """Generate a production-ready software architecture."""

        prompt = f"""
You are a world-class software architect.

Based on these requirements:

{requirements.model_dump_json(indent=2)}

Design a production-ready software architecture.

Return ONLY valid JSON.

Use EXACTLY this structure:

{{
  "frontend": {{
    "framework": "",
    "pages": [
      {{
        "name": "",
        "description": ""
      }}
    ]
  }},
  "backend": {{
    "framework": "",
    "services": [
      {{
        "name": "",
        "technology": "",
        "description": ""
      }}
    ]
  }},
  "database": {{
    "type": "",
    "tables": [
      {{
        "name": "",
        "purpose": ""
      }}
    ]
  }},
  "external_services": [
    {{
      "name": "",
      "category": "",
      "description": ""
    }}
  ]
}}

Return ONLY JSON.
"""

        return self.llm.generate_json(
            prompt=prompt,
            schema=ArchitectureResponse,
        )