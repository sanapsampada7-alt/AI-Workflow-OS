from typing import Any

from sqlalchemy.orm import Session

from app.core.artifact_types import ArtifactType
from app.orchestrator.ai_orchestrator import AIOrchestrator

from app.schemas.api_generation import APIGenerationResponse
from app.schemas.architecture import ArchitectureResponse
from app.schemas.build import BuildResponse
from app.schemas.export import ExportResponse
from app.schemas.intent import IntentResponse
from app.schemas.model_generation import ModelGenerationResponse
from app.schemas.project_context import ProjectContext
from app.schemas.repository import RepositoryGenerationResponse
from app.schemas.requirements import RequirementsResponse
from app.schemas.service_generation import ServiceGenerationResponse
from app.schemas.task import TaskResponse
from app.schemas.workflow import WorkflowResponse
from app.schemas.project_validation import ValidationResponse

from app.services.artifact_service import ArtifactService
from app.services.export_service import ExportService
from app.services.file_generation_service import FileGenerationService
from app.services.llm_service import LLMService
from app.services.project_validator import ProjectValidator


class ExecutionService:
    """
    Coordinates the complete AI workflow.
    """

    def __init__(self, db: Session):
        self.db = db

        self.orchestrator = AIOrchestrator()

        self.artifact_service = ArtifactService(db)

        self.file_generation_service = (
            FileGenerationService()
        )

        self.export_service = ExportService()

        self.project_validator = ProjectValidator()

    # ==========================================================
    # Helpers
    # ==========================================================

    def _load_latest_artifact(
        self,
        context: ProjectContext,
        artifact_type: ArtifactType,
    ) -> dict[str, Any] | None:

        artifact = self.artifact_service.get_latest(
            project_id=context.project_id,
            artifact_type=artifact_type,
        )

        if artifact is None:
            return None

        return artifact.content

    def _validate_and_load(
        self,
        context: ProjectContext,
        artifact_type: ArtifactType,
        schema: type[Any],
    ) -> Any:

        artifact = self._load_latest_artifact(
            context,
            artifact_type,
        )

        if artifact is None:
            raise ValueError(
                f"{artifact_type.value} artifact not found."
            )

        return schema.model_validate(artifact)

    def _save_artifact(
        self,
        context: ProjectContext,
        artifact_type: ArtifactType,
        payload: Any,
    ):

        self.artifact_service.save_artifact(
            project_id=context.project_id,
            artifact_type=artifact_type.value,
            content=payload.model_dump(),
        )

    def _update_context(
        self,
        context: ProjectContext,
        artifact_type: ArtifactType,
        payload: Any,
    ) -> ProjectContext:

        setattr(
            context,
            artifact_type.value,
            payload,
        )

        return context

    def _safe_generate(
        self,
        generator,
        *args,
        fallback,
    ):

        try:
            return generator(*args)

        except Exception as exc:
            print(
                f"Generation failed: {exc}. "
                "Using deterministic fallback."
            )

            return fallback

    # ==========================================================
    # Intent
    # ==========================================================

    def generate_intent(
        self,
        context: ProjectContext,
    ) -> ProjectContext:

        intent = self._safe_generate(
            self.orchestrator.generate_intent,
            context.prompt,
            fallback=LLMService()._build_fallback_payload(
                IntentResponse
            ),
        )

        if not isinstance(intent, IntentResponse):
            intent = IntentResponse.model_validate(intent)

        self._save_artifact(
            context,
            ArtifactType.INTENT,
            intent,
        )

        return self._update_context(
            context,
            ArtifactType.INTENT,
            intent,
        )

    # ==========================================================
    # Requirements
    # ==========================================================

    def generate_requirements(
        self,
        context: ProjectContext,
    ) -> ProjectContext:

        intent = self._validate_and_load(
            context,
            ArtifactType.INTENT,
            IntentResponse,
        )

        requirements = self._safe_generate(
            self.orchestrator.generate_requirements,
            intent,
            fallback=LLMService()._build_fallback_payload(
                RequirementsResponse
            ),
        )

        if not isinstance(
            requirements,
            RequirementsResponse,
        ):
            requirements = (
                RequirementsResponse.model_validate(
                    requirements
                )
            )

        self._save_artifact(
            context,
            ArtifactType.REQUIREMENTS,
            requirements,
        )

        return self._update_context(
            context,
            ArtifactType.REQUIREMENTS,
            requirements,
        )

    # ==========================================================
    # Architecture
    # ==========================================================

    def generate_architecture(
        self,
        context: ProjectContext,
    ) -> ProjectContext:

        requirements = self._validate_and_load(
            context,
            ArtifactType.REQUIREMENTS,
            RequirementsResponse,
        )

        architecture = self._safe_generate(
            self.orchestrator.generate_architecture,
            requirements,
            fallback=LLMService()._build_fallback_payload(
                ArchitectureResponse
            ),
        )

        if not isinstance(
            architecture,
            ArchitectureResponse,
        ):
            architecture = (
                ArchitectureResponse.model_validate(
                    architecture
                )
            )

        self._save_artifact(
            context,
            ArtifactType.ARCHITECTURE,
            architecture,
        )

        return self._update_context(
            context,
            ArtifactType.ARCHITECTURE,
            architecture,
        )

    # ==========================================================
    # Workflow
    # ==========================================================

    def generate_workflow(
        self,
        context: ProjectContext,
    ) -> ProjectContext:

        architecture = self._validate_and_load(
            context,
            ArtifactType.ARCHITECTURE,
            ArchitectureResponse,
        )

        workflow = self._safe_generate(
            self.orchestrator.generate_workflow,
            architecture,
            fallback=LLMService()._build_fallback_payload(
                WorkflowResponse
            ),
        )

        if not isinstance(
            workflow,
            WorkflowResponse,
        ):
            workflow = WorkflowResponse.model_validate(
                workflow
            )

        self._save_artifact(
            context,
            ArtifactType.WORKFLOW,
            workflow,
        )

        return self._update_context(
            context,
            ArtifactType.WORKFLOW,
            workflow,
        )

    # ==========================================================
    # Tasks
    # ==========================================================

    def generate_tasks(
        self,
        context: ProjectContext,
    ) -> ProjectContext:

        workflow = self._validate_and_load(
            context,
            ArtifactType.WORKFLOW,
            WorkflowResponse,
        )

        tasks = self._safe_generate(
            self.orchestrator.generate_tasks,
            workflow,
            fallback=LLMService()._build_fallback_payload(
                TaskResponse
            ),
        )

        if not isinstance(
            tasks,
            TaskResponse,
        ):
            tasks = TaskResponse.model_validate(tasks)

        self._save_artifact(
            context,
            ArtifactType.TASKS,
            tasks,
        )

        return self._update_context(
            context,
            ArtifactType.TASKS,
            tasks,
        )

    # ==========================================================
    # Models
    # ==========================================================

    def generate_models(
        self,
        context: ProjectContext,
    ) -> ProjectContext:

        tasks = self._validate_and_load(
            context,
            ArtifactType.TASKS,
            TaskResponse,
        )

        models = self._safe_generate(
            self.orchestrator.generate_models,
            tasks,
            fallback=LLMService()._build_fallback_payload(
                ModelGenerationResponse
            ),
        )

        if not isinstance(
            models,
            ModelGenerationResponse,
        ):
            models = (
                ModelGenerationResponse.model_validate(
                    models
                )
            )

        self._save_artifact(
            context,
            ArtifactType.MODELS,
            models,
        )

        return self._update_context(
            context,
            ArtifactType.MODELS,
            models,
        )

    # ==========================================================
    # Repositories
    # ==========================================================

    def generate_repositories(
        self,
        context: ProjectContext,
    ) -> ProjectContext:

        models = self._validate_and_load(
            context,
            ArtifactType.MODELS,
            ModelGenerationResponse,
        )

        repositories = self._safe_generate(
            self.orchestrator.generate_repositories,
            models,
            fallback=LLMService()._build_fallback_payload(
                RepositoryGenerationResponse
            ),
        )

        if not isinstance(
            repositories,
            RepositoryGenerationResponse,
        ):
            repositories = (
                RepositoryGenerationResponse.model_validate(
                    repositories
                )
            )

        self._save_artifact(
            context,
            ArtifactType.REPOSITORIES,
            repositories,
        )

        return self._update_context(
            context,
            ArtifactType.REPOSITORIES,
            repositories,
        )

    # ==========================================================
    # Services
    # ==========================================================

    def generate_services(
        self,
        context: ProjectContext,
    ) -> ProjectContext:

        repositories = self._validate_and_load(
            context,
            ArtifactType.REPOSITORIES,
            RepositoryGenerationResponse,
        )

        services = self._safe_generate(
            self.orchestrator.generate_services,
            repositories,
            fallback=LLMService()._build_fallback_payload(
                ServiceGenerationResponse
            ),
        )

        if not isinstance(
            services,
            ServiceGenerationResponse,
        ):
            services = (
                ServiceGenerationResponse.model_validate(
                    services
                )
            )

        self._save_artifact(
            context,
            ArtifactType.SERVICES,
            services,
        )

        return self._update_context(
            context,
            ArtifactType.SERVICES,
            services,
        )

    # ==========================================================
    # APIs
    # ==========================================================

    def generate_apis(
        self,
        context: ProjectContext,
    ) -> ProjectContext:

        services = self._validate_and_load(
            context,
            ArtifactType.SERVICES,
            ServiceGenerationResponse,
        )

        apis = self._safe_generate(
            self.orchestrator.generate_apis,
            services,
            fallback=LLMService()._build_fallback_payload(
                APIGenerationResponse
            ),
        )

        if not isinstance(
            apis,
            APIGenerationResponse,
        ):
            apis = APIGenerationResponse.model_validate(
                apis
            )

        self._save_artifact(
            context,
            ArtifactType.APIS,
            apis,
        )

        return self._update_context(
            context,
            ArtifactType.APIS,
            apis,
        )

    # ==========================================================
    # Full Pipeline
    # ==========================================================

    def generate_pipeline(
        self,
        context: ProjectContext,
    ) -> ProjectContext:

        self.generate_intent(context)
        self.generate_requirements(context)
        self.generate_architecture(context)
        self.generate_workflow(context)
        self.generate_tasks(context)
        self.generate_models(context)
        self.generate_repositories(context)
        self.generate_services(context)
        self.generate_apis(context)

        return context

    # ==========================================================
    # Build
    # ==========================================================

    def build_project(
        self,
        context: ProjectContext,
    ) -> BuildResponse:

        models = self._validate_and_load(
            context,
            ArtifactType.MODELS,
            ModelGenerationResponse,
        )

        repositories = self._validate_and_load(
            context,
            ArtifactType.REPOSITORIES,
            RepositoryGenerationResponse,
        )

        services = self._validate_and_load(
            context,
            ArtifactType.SERVICES,
            ServiceGenerationResponse,
        )

        apis = self._validate_and_load(
            context,
            ArtifactType.APIS,
            APIGenerationResponse,
        )

        artifacts = []

        artifacts.extend(models.models)
        artifacts.extend(repositories.repositories)
        artifacts.extend(services.services)
        artifacts.extend(apis.apis)

        result = self.file_generation_service.build_project(
            project_name=models.project_name,
            artifacts=artifacts,
        )

        return BuildResponse(**result)

    # ==========================================================
    # Validate
    # ==========================================================

    def validate_project(
        self,
        context: ProjectContext,
    ) -> ValidationResponse:
        """
        Validate a generated project.
        """

        models = self._validate_and_load(
            context,
            ArtifactType.MODELS,
            ModelGenerationResponse,
        )

        return self.project_validator.validate(
            project_name=models.project_name,
        )

    # ==========================================================
    # Export
    # ==========================================================

    def export_project(
        self,
        context: ProjectContext,
    ) -> ExportResponse:

        models = self._validate_and_load(
            context,
            ArtifactType.MODELS,
            ModelGenerationResponse,
        )

        result = self.export_service.export_project(
            project_name=models.project_name,
        )

        return ExportResponse(**result)