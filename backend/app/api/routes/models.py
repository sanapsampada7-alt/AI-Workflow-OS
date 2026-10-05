from fastapi import APIRouter, Depends

from app.api.dependencies import get_execution_service
from app.schemas.model_generation import ModelGenerationResponse
from app.services.execution_service import ExecutionService

router = APIRouter(
    prefix="/api/v1/models",
    tags=["Model Generator"],
)


@router.get(
    "/generate",
    response_model=ModelGenerationResponse,
)
def generate_models(
    prompt: str,
    execution_service: ExecutionService = Depends(
        get_execution_service
    ),
):
    """
    Generate SQLAlchemy models.
    """
    return execution_service.generate_models(prompt)