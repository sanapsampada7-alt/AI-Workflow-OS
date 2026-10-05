from typing import List
from uuid import UUID

from sqlalchemy.orm import Session

from app.models.artifact import Artifact


class ArtifactRepository:
    """Handles database operations for AI artifacts."""

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        artifact: Artifact,
    ) -> Artifact:
        """
        Save a new artifact.
        """
        self.db.add(artifact)
        self.db.commit()
        self.db.refresh(artifact)
        return artifact

    def get_by_id(
        self,
        artifact_id: UUID,
    ) -> Artifact | None:
        """
        Get an artifact by its ID.
        """
        return (
            self.db.query(Artifact)
            .filter(Artifact.id == artifact_id)
            .first()
        )

    def get_latest(
        self,
        project_id: UUID,
        artifact_type: str,
    ) -> Artifact | None:
        """
        Get the latest version of a specific artifact.
        """
        return (
            self.db.query(Artifact)
            .filter(
                Artifact.project_id == project_id,
                Artifact.artifact_type == artifact_type,
            )
            .order_by(Artifact.version.desc())
            .first()
        )

    def list_project_artifacts(
        self,
        project_id: UUID,
    ) -> List[Artifact]:
        """
        List all artifacts for a project.
        """
        return (
            self.db.query(Artifact)
            .filter(Artifact.project_id == project_id)
            .order_by(Artifact.created_at.desc())
            .all()
        )

    def delete(
        self,
        artifact_id: UUID,
    ) -> bool:
        """
        Delete an artifact.
        """
        artifact = (
            self.db.query(Artifact)
            .filter(Artifact.id == artifact_id)
            .first()
        )

        if artifact is None:
            return False

        self.db.delete(artifact)
        self.db.commit()

        return True

    def get_next_version(
        self,
        project_id: UUID,
        artifact_type: str,
    ) -> int:
        """
        Calculate the next version number for an artifact.
        """
        latest = self.get_latest(
            project_id,
            artifact_type,
        )

        if latest is None:
            return 1

        return latest.version + 1