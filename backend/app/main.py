from fastapi import FastAPI

from app.api.routes.projects import router as projects_router
from app.api.routes.intent import router as intent_router
from app.api.routes.requirements import router as requirements_router
from app.api.routes.architecture import router as architecture_router
from app.api.routes.workflow import router as workflow_router
from app.api.routes.tasks import router as tasks_router
from app.api.routes.models import router as models_router
from app.api.routes.project_execution import router as project_execution_router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles


app = FastAPI(
    title="AI Workflow OS Backend",
    description="Backend API for the AI Workflow OS",
    version="1.0.0",
)
 
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount(
    "/downloads",
    StaticFiles(directory="exports"),
    name="downloads",
)

@app.get("/")
def read_root():
    """Root endpoint."""
    return {
        "message": "AI Workflow OS Backend Running"
    }


@app.get("/health")
def health():
    """Health check endpoint."""
    return {
        "status": "healthy"
    }


# Register API routers
app.include_router(projects_router)
app.include_router(project_execution_router)
app.include_router(intent_router)
app.include_router(requirements_router)
app.include_router(architecture_router)
app.include_router(workflow_router)
app.include_router(tasks_router)
app.include_router(models_router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8010,
        reload=True,
    )