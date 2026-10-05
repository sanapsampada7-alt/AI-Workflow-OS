from uuid import UUID

from sqlalchemy.orm import Session

from app.core.artifact_types import ArtifactType
from app.models.artifact import Artifact
from app.repositories.artifact_repository import ArtifactRepository


class ArtifactService:
    """
    Service responsible for managing project artifacts.
    """

    def __init__(self, db: Session):
        self.repository = ArtifactRepository(db)

    def save_artifact(
        self,
        project_id: UUID,
        artifact_type: str,
        content: dict,
    ) -> Artifact:
        """
        Save a new artifact and automatically increment its version.
        """

        version = self.repository.get_next_version(
            project_id,
            artifact_type,
        )

        artifact = Artifact(
            project_id=project_id,
            artifact_type=artifact_type,
            content=content,
            version=version,
        )

        return self.repository.create(artifact)

    def get_latest(
        self,
        project_id: UUID,
        artifact_type: ArtifactType,
    ) -> Artifact | None:
        """
        Return the latest artifact of the requested type.
        """

        return self.repository.get_latest(
            project_id,
            artifact_type.value,
        )

    def list_project_artifacts(
        self,
        project_id: UUID,
    ):
        """
        Return all artifacts belonging to a project.
        """

        return self.repository.list_project_artifacts(
            project_id,
        )

    def delete_artifact(
        self,
        artifact_id: UUID,
    ):
        """
        Delete an artifact.
        """

        return self.repository.delete(
            artifact_id,
        )