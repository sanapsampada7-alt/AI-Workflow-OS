from fastapi import APIRouter

from app.orchestrator.ai_orchestrator import AIOrchestrator

router = APIRouter(
    prefix="/api/v1/intent",
    tags=["Intent Agent"],
)

orchestrator = AIOrchestrator()


@router.get(
    "/analyze",
)
def analyze_intent(prompt: str):
    """
    Analyze project intent.
    """
    return orchestrator.generate_intent(prompt)