from fastapi import APIRouter

from app.orchestrator.ai_orchestrator import AIOrchestrator
from app.schemas.architecture import ArchitectureResponse

router = APIRouter(
    prefix="/api/v1/architecture",
    tags=["Architecture Agent"],
)

orchestrator = AIOrchestrator()


@router.get(
    "/analyze",
    response_model=ArchitectureResponse,
)
def analyze_architecture(prompt: str):
    """
    Generate software architecture
    from a natural language prompt.
    """
    return orchestrator.generate_architecture(prompt)