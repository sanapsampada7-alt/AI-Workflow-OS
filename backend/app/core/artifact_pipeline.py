from uuid import UUID

from app.core.artifact_types import ArtifactType


class ArtifactPipeline:
    """
    Executes artifact generation pipelines.
    """

    def __init__(self, execution_service):
        self.execution_service = execution_service

    def execute(
        self,
        project_id: UUID,
        artifact_type: ArtifactType,
    ):
        """
        Execute generation of a single artifact.
        """

        if artifact_type == ArtifactType.INTENT:
            return self.execution_service.generate_intent(
                project_id,
            )

        raise NotImplementedError(
            f"{artifact_type} not implemented."
        )