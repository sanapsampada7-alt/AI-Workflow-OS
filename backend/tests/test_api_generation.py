import unittest
from unittest.mock import MagicMock
from uuid import uuid4

from app.schemas.api_generation import APIGenerationResponse
from app.schemas.project_context import ProjectContext
from app.schemas.service_generation import ServiceGenerationResponse
from app.services.execution_service import ExecutionService


class ExecutionServiceTests(unittest.TestCase):
    def test_generate_apis_uses_latest_services_artifact_and_saves_new_artifact(self):
        db = MagicMock()
        service = ExecutionService(db)
        context = ProjectContext(project_id=uuid4(), prompt="Build an API")

        service.artifact_service.get_latest = MagicMock(
            return_value=MagicMock(
                content=ServiceGenerationResponse(
                    project_name="Sample Project",
                    services=[
                        {
                            "file_path": "app/services/user_service.py",
                            "class_name": "UserService",
                            "code": "class UserService:\n    pass\n",
                        }
                    ],
                ).model_dump(),
            )
        )
        generated_apis = APIGenerationResponse(
            project_name="Sample Project",
            apis=[
                {
                    "file_path": "app/api/routes/users.py",
                    "class_name": "UserRouter",
                    "code": "from fastapi import APIRouter\n\nrouter = APIRouter()\n",
                }
            ],
        )
        service.orchestrator.generate_apis = MagicMock(return_value=generated_apis)
        service.artifact_service.save_artifact = MagicMock()

        updated_context = service.generate_apis(context)

        self.assertIsNotNone(updated_context.apis)
        self.assertEqual(updated_context.apis.project_name, "Sample Project")
        self.assertEqual(updated_context.apis.apis[0].class_name, "UserRouter")
        service.orchestrator.generate_apis.assert_called_once()
        service.artifact_service.save_artifact.assert_called_once()


if __name__ == "__main__":
    unittest.main()
