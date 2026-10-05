from fastapi import APIRouter

from app.orchestrator.ai_orchestrator import AIOrchestrator
from app.schemas.workflow import WorkflowResponse

router = APIRouter(
    prefix="/api/v1/workflow",
    tags=["Workflow Agent"],
)

orchestrator = AIOrchestrator()


@router.get(
    "/analyze",
    response_model=WorkflowResponse,
)
def analyze_workflow(prompt: str):
    """
    Generate a complete software development workflow.
    """
    return orchestrator.generate_workflow(prompt)