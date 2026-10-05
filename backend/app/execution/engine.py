from typing import Any
from uuid import UUID

from sqlalchemy.orm import Session

from app.services.artifact_service import ArtifactService


class ExecutionEngine:
    """
    Executes AI agents and stores generated artifacts.
    """

    def __init__(self, db: Session):
        self.artifact_service = ArtifactService(db)

    def execute(
        self,
        *,
        project_id: UUID,
        artifact_type: str,
        generator,
    ) -> Any:
        """
        Execute an AI generator and persist its output.
        """

        result = generator()

        self.artifact_service.save_artifact(
            project_id=project_id,
            artifact_type=artifact_type,
            content=result.model_dump(),
        )

        return result