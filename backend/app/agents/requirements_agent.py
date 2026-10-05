from app.schemas.intent import IntentResponse
from app.schemas.requirements import RequirementsResponse
from app.services.llm_service import LLMService


class RequirementsAgent:
    """Extract structured software requirements."""

    def __init__(self):
        self.llm = LLMService()

    def analyze(
        self,
        intent: IntentResponse,
    ) -> RequirementsResponse:

        prompt = f"""
You are a senior software architect.

Analyze this project:

{intent.model_dump_json(indent=2)}

Return ONLY JSON.

Schema:

{{
    "functional_requirements": [],
    "non_functional_requirements": [],
    "constraints": []
}}
"""

        return self.llm.generate_json(
            prompt,
            RequirementsResponse,
        )