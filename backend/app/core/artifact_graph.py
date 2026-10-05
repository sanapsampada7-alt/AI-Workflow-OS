from app.core.artifact_types import ArtifactType


ARTIFACT_DEPENDENCIES = {
    ArtifactType.INTENT: None,

    ArtifactType.REQUIREMENTS:
        ArtifactType.INTENT,

    ArtifactType.ARCHITECTURE:
        ArtifactType.REQUIREMENTS,

    ArtifactType.WORKFLOW:
        ArtifactType.ARCHITECTURE,

    ArtifactType.TASKS:
        ArtifactType.WORKFLOW,

    ArtifactType.MODELS:
        ArtifactType.TASKS,

    ArtifactType.REPOSITORIES:
        ArtifactType.MODELS,

    ArtifactType.SERVICES:
        ArtifactType.REPOSITORIES,

    ArtifactType.APIS:
        ArtifactType.SERVICES,

    ArtifactType.FRONTEND:
        ArtifactType.APIS,

    ArtifactType.DOCKER:
        ArtifactType.FRONTEND,
}