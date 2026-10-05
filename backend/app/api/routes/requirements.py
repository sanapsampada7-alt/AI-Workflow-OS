from fastapi import APIRouter

from app.orchestrator.ai_orchestrator import AIOrchestrator
from app.schemas.requirements import RequirementsResponse

router = APIRouter(
    prefix="/api/v1/requirements",
    tags=["Requirements Agent"],
)

orchestrator = AIOrchestrator()


@router.get(
    "/analyze",
    response_model=RequirementsResponse,
)
def analyze_requirements(prompt: str):
    """
    Generate software requirements
    from a natural language prompt.
    """
    return orchestrator.generate_requirements(prompt)