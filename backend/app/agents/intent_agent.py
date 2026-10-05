from app.schemas.intent import IntentResponse
from app.services.llm_service import LLMService


class IntentAgent:
    """AI agent that extracts structured project intent."""

    def __init__(self):
        self.llm = LLMService()

    def analyze(self, prompt: str) -> IntentResponse:
        """Analyze a natural language prompt."""

        system_prompt = f"""
You are an expert software architect.

Analyze the user's project description.

Return ONLY valid JSON.

Use this exact schema:

{{
  "project_name": "",
  "project_type": "",
  "modules": [],
  "technologies": [],
  "priority": "",
  "estimated_complexity": ""
}}

User Prompt:

{prompt}
"""

        return self.llm.generate_json(
            prompt=system_prompt,
            schema=IntentResponse,
        )