from fastapi import APIRouter

from app.orchestrator.ai_orchestrator import AIOrchestrator
from app.schemas.task import TaskResponse

router = APIRouter(
    prefix="/api/v1/tasks",
    tags=["Task Generator"],
)

orchestrator = AIOrchestrator()


@router.get(
    "/analyze",
    response_model=TaskResponse,
)
def analyze_tasks(prompt: str):
    """
    Generate implementation tasks
    from a natural language prompt.
    """
    return orchestrator.generate_tasks(prompt)