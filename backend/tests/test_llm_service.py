import unittest
from unittest.mock import patch

from app.schemas.intent import IntentResponse
from app.services.llm_service import LLMService


class LLMServiceTests(unittest.TestCase):
    def test_generate_json_returns_fallback_when_generation_errors(self):
        service = LLMService.__new__(LLMService)

        with patch.object(service, "generate", side_effect=RuntimeError("boom")):
            response = service.generate_json("prompt", IntentResponse)

        self.assertIsInstance(response, IntentResponse)
        self.assertEqual(response.project_name, "Fallback Project")


if __name__ == "__main__":
    unittest.main()
