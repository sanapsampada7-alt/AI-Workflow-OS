import json
import time
from typing import Any, Type, TypeVar

from google import genai
from google.genai.errors import ClientError, ServerError
from pydantic import BaseModel, ValidationError

from app.core.config import settings


T = TypeVar("T", bound=BaseModel)


class LLMService:
    """
    Service responsible for interacting with Gemini.

    Supports:
    - plain text generation
    - structured JSON generation
    - Pydantic validation
    - graceful fallback when Gemini is unavailable
    """

    MAX_RETRIES = 3
    RETRY_DELAY = 3

    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is missing.")

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY,
        )

    def generate(self, prompt: str) -> str:
        """
        Generate plain text using Gemini.

        Quota errors are not repeatedly retried.
        """

        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

        for attempt in range(self.MAX_RETRIES):
            try:
                response = self.client.models.generate_content(
                    model=settings.GEMINI_MODEL,
                    contents=prompt,
                )

                if not response.text:
                    raise RuntimeError(
                        "Gemini returned an empty response."
                    )

                return response.text

            except ClientError as exc:
                error_text = str(exc).lower()

                # Do not waste time retrying a quota error.
                if (
                    "quota" in error_text
                    or "429" in error_text
                    or "resource_exhausted" in error_text
                ):
                    print(
                        "\nGemini quota limit reached."
                    )
                    return self._fallback_text(
                        prompt,
                        exc,
                    )

                if attempt < self.MAX_RETRIES - 1:
                    time.sleep(
                        self.RETRY_DELAY * (attempt + 1)
                    )
                    continue

                return self._fallback_text(
                    prompt,
                    exc,
                )

            except ServerError as exc:
                if attempt < self.MAX_RETRIES - 1:
                    time.sleep(
                        self.RETRY_DELAY * (attempt + 1)
                    )
                    continue

                return self._fallback_text(
                    prompt,
                    exc,
                )

            except Exception as exc:
                return self._fallback_text(
                    prompt,
                    exc,
                )

        return self._fallback_text(
            prompt,
            RuntimeError("Gemini request failed."),
        )

    def generate_json(
        self,
        prompt: str,
        schema: Type[T],
    ) -> T:
        """
        Generate JSON and validate it against a Pydantic schema.

        This signature is important because all generation agents
        pass both prompt and schema.
        """

        try:
            response = self.generate(prompt)

        except Exception as exc:
            response = self._fallback_text(
                prompt,
                exc,
            )

        print("\n" + "=" * 80)
        print(
            f"VALIDATING AGAINST: {schema.__name__}"
        )
        print("=" * 80)
        print(response)
        print("=" * 80 + "\n")

        response = self._clean_json_response(
            response
        )

        try:
            data = json.loads(response)

        except json.JSONDecodeError:
            print(
                "Gemini response was not valid JSON. "
                "Using schema fallback."
            )

            fallback_data = (
                self._build_fallback_payload(schema)
            )

            return schema.model_validate(
                fallback_data
            )

        try:
            return schema.model_validate(
                data
            )

        except ValidationError as exc:
            print(
                "Gemini JSON failed schema validation:"
            )
            print(exc)

            fallback_data = (
                self._build_fallback_payload(schema)
            )

            return schema.model_validate(
                fallback_data
            )

    @staticmethod
    def _clean_json_response(
        response: str,
    ) -> str:
        """
        Remove Markdown code fences from an LLM response.
        """

        text = response.strip()

        if text.startswith("```"):
            lines = text.splitlines()

            if lines:
                lines = lines[1:]

            if lines and lines[-1].strip() == "```":
                lines = lines[:-1]

            text = "\n".join(lines).strip()

        text = text.replace(
            "```json",
            "",
        ).replace(
            "```",
            "",
        ).strip()

        return text

    def _fallback_text(
        self,
        prompt: str,
        exc: Exception,
    ) -> str:
        """
        Return deterministic JSON text when Gemini is unavailable.
        """

        return json.dumps(
            {
                "fallback": True,
                "reason": str(exc),
                "prompt_excerpt": prompt[:500],
            }
        )

    def _build_fallback_payload(
        self,
        schema: Type[T],
    ) -> dict[str, Any]:
        """
        Build schema-compatible fallback payloads.

        These payloads are used by ExecutionService and the
        generation agents when Gemini is unavailable.
        """

        schema_name = schema.__name__

        if schema_name == "IntentResponse":
            return {
                "project_name": "Fallback Project",
                "project_type": "Web Application",
                "modules": [
                    "Core functionality"
                ],
                "technologies": [
                    "Python",
                    "FastAPI"
                ],
                "priority": "Medium",
                "estimated_complexity": "Medium",
            }

        if schema_name == "RequirementsResponse":
            return {
                "functional_requirements": [
                    "Core user workflow"
                ],
                "non_functional_requirements": [
                    "Reliable and maintainable implementation"
                ],
                "constraints": [
                    "Use the existing backend stack"
                ],
            }

        if schema_name == "ArchitectureResponse":
            return {
                "frontend": {
                    "framework": "React",
                    "pages": [
                        {
                            "name": "Home",
                            "description": (
                                "Primary application view"
                            ),
                        }
                    ],
                },
                "backend": {
                    "framework": "FastAPI",
                    "services": [
                        {
                            "name": "CoreService",
                            "technology": "Python",
                            "description": (
                                "Handles business logic"
                            ),
                        }
                    ],
                },
                "database": {
                    "type": "PostgreSQL",
                    "tables": [
                        {
                            "name": "items",
                            "purpose": (
                                "Stores core records"
                            ),
                        }
                    ],
                },
                "external_services": [],
            }

        if schema_name == "WorkflowResponse":
            return {
                "project_name": "Fallback Project",
                "total_phases": 1,
                "estimated_total_hours": 8,
                "phases": [
                    {
                        "id": 1,
                        "name": "Implementation",
                        "objective": "Deliver the MVP",
                        "tasks": [
                            {
                                "id": 1,
                                "name": "Build core flow",
                                "description": (
                                    "Implement the primary workflow"
                                ),
                                "estimated_hours": 8,
                                "priority": "Medium",
                            }
                        ],
                    }
                ],
            }

        if schema_name == "TaskResponse":
            return {
                "project_name": "Fallback Project",
                "total_tasks": 1,
                "phases": [
                    {
                        "id": 1,
                        "name": "Implementation",
                        "tasks": [
                            {
                                "id": 1,
                                "title": "Implement core feature",
                                "description": (
                                    "Cover the primary flow"
                                ),
                                "file_path": "app/main.py",
                                "estimated_hours": 8,
                                "priority": "Medium",
                                "dependencies": [],
                            }
                        ],
                    }
                ],
            }

        if schema_name == "ModelGenerationResponse":
            return {
                "project_name": "Fallback Project",
                "models": [
                    {
                        "file_path": (
                            "app/models/fallback.py"
                        ),
                        "class_name": "FallbackModel",
                        "code": (
                            "from typing import Optional\n\n"
                            "class FallbackModel:\n"
                            "    pass\n"
                        ),
                    }
                ],
            }

        if schema_name == "RepositoryGenerationResponse":
            return {
                "project_name": "Fallback Project",
                "repositories": [
                    {
                        "file_path": (
                            "app/repositories/"
                            "fallback_repository.py"
                        ),
                        "class_name": "FallbackRepository",
                        "code": (
                            "class FallbackRepository:\n"
                            "    pass\n"
                        ),
                    }
                ],
            }

        if schema_name == "ServiceGenerationResponse":
            return {
                "project_name": "Fallback Project",
                "services": [
                    {
                        "file_path": (
                            "app/services/"
                            "fallback_service.py"
                        ),
                        "class_name": "FallbackService",
                        "code": (
                            "class FallbackService:\n"
                            "    pass\n"
                        ),
                    }
                ],
            }

        if schema_name == "APIGenerationResponse":
            return {
                "project_name": "Fallback Project",
                "apis": [
                    {
                        "file_path": (
                            "app/api/routes/fallback.py"
                        ),
                        "class_name": "FallbackRouter",
                        "code": (
                            "from fastapi import APIRouter\n"
                            "\n"
                            "router = APIRouter(\n"
                            '    prefix="/fallback",\n'
                            '    tags=["Fallback"],\n'
                            ")\n"
                            "\n"
                            "\n"
                            '@router.get("/")\n'
                            "def get_fallback():\n"
                            "    return {\n"
                            '        "message": '
                            '"Fallback API is working"\n'
                            "    }\n"
                            "\n"
                            "\n"
                            '@router.get("/health")\n'
                            "def fallback_health():\n"
                            "    return {\n"
                            '        "status": "healthy"\n'
                            "    }\n"
                        ),
                    }
                ],
            }

        raise ValueError(
            f"No fallback payload defined for "
            f"schema: {schema_name}"
        )