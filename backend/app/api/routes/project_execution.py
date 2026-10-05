from typing import Any
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status

from app.api.dependencies import get_execution_service, get_project_service
from app.schemas.api_generation import APIGenerationResponse
from app.schemas.architecture import ArchitectureResponse
from app.schemas.intent import IntentResponse
from app.schemas.model_generation import ModelGenerationResponse
from app.schemas.project_context import ProjectContext
from app.schemas.repository import RepositoryGenerationResponse
from app.schemas.requirements import RequirementsResponse
from app.schemas.service_generation import ServiceGenerationResponse
from app.schemas.task import TaskResponse
from app.schemas.workflow import WorkflowResponse
from app.services.execution_service import ExecutionService
from app.services.project_service import ProjectService
from app.schemas.build import BuildResponse
from app.schemas.export import ExportResponse
from app.schemas.project_validation import ValidationResponse

router = APIRouter(
    prefix="/api/v1/projects",
    tags=["Project Execution"],
)


def _build_context(
    project_id: UUID,
    project: Any,
) -> ProjectContext:
    return ProjectContext(project_id=project_id, prompt=project.prompt)


def _get_project_or_404(
    project_id: UUID,
    project_service: ProjectService,
) -> Any:
    try:
        return project_service.get_project(str(project_id))
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found") from exc


@router.post("/{project_id}/intent", response_model=IntentResponse)
def generate_intent(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    project = _get_project_or_404(project_id, project_service)
    context = _build_context(project_id, project)
    context = execution_service.generate_intent(context)
    return context.intent


@router.post("/{project_id}/requirements", response_model=RequirementsResponse)
def generate_requirements(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    project = _get_project_or_404(project_id, project_service)
    context = _build_context(project_id, project)
    context = execution_service.generate_requirements(context)
    return context.requirements


@router.post("/{project_id}/architecture", response_model=ArchitectureResponse)
def generate_architecture(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    project = _get_project_or_404(project_id, project_service)
    context = _build_context(project_id, project)
    context = execution_service.generate_architecture(context)
    return context.architecture


@router.post("/{project_id}/workflow", response_model=WorkflowResponse)
def generate_workflow(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    project = _get_project_or_404(project_id, project_service)
    context = _build_context(project_id, project)
    context = execution_service.generate_workflow(context)
    return context.workflow


@router.post("/{project_id}/tasks", response_model=TaskResponse)
def generate_tasks(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    project = _get_project_or_404(project_id, project_service)
    context = _build_context(project_id, project)
    context = execution_service.generate_tasks(context)
    return context.tasks


@router.post("/{project_id}/models", response_model=ModelGenerationResponse)
def generate_models(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    project = _get_project_or_404(project_id, project_service)
    context = _build_context(project_id, project)
    context = execution_service.generate_models(context)
    return context.models


@router.post("/{project_id}/repositories", response_model=RepositoryGenerationResponse)
def generate_repositories(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    project = _get_project_or_404(project_id, project_service)
    context = _build_context(project_id, project)
    context = execution_service.generate_repositories(context)
    return context.repositories


@router.post("/{project_id}/services", response_model=ServiceGenerationResponse)
def generate_services(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    project = _get_project_or_404(project_id, project_service)
    context = _build_context(project_id, project)
    context = execution_service.generate_services(context)
    return context.services


@router.post("/{project_id}/apis", response_model=APIGenerationResponse)
def generate_apis(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    project = _get_project_or_404(project_id, project_service)
    context = _build_context(project_id, project)
    context = execution_service.generate_apis(context)
    return context.apis


@router.post("/{project_id}/generate")
def generate_full_pipeline(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    project = _get_project_or_404(project_id, project_service)
    context = _build_context(project_id, project)
    context = execution_service.generate_pipeline(context)
    return context
@router.post(
    "/{project_id}/build",
    response_model=BuildResponse,
)
def build_project(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(
        get_execution_service,
    ),
):
    project = _get_project_or_404(
        project_id,
        project_service,
    )

    context = _build_context(
        project_id,
        project,
    )

    return execution_service.build_project(
        context,
    )
@router.post(
    "/{project_id}/validate",
    response_model=ValidationResponse,
)
def validate_project(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    """
    Validate the generated project.
    """

    project = _get_project_or_404(
        project_id,
        project_service,
    )

    context = _build_context(
        project_id,
        project,
    )

    return execution_service.validate_project(
        context,
    )


@router.post(
    "/{project_id}/export",
    response_model=ExportResponse,
)
def export_project(
    project_id: UUID,
    project_service: ProjectService = Depends(get_project_service),
    execution_service: ExecutionService = Depends(get_execution_service),
):
    """
    Export the generated project as a ZIP archive.
    """

    project = _get_project_or_404(
        project_id,
        project_service,
    )

    context = _build_context(
        project_id,
        project,
    )

    return execution_service.export_project(
        context,
    )