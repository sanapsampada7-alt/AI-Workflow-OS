from app.agents.architecture_agent import ArchitectureAgent
from app.agents.code_generation.api_generator import APIGeneratorAgent
from app.agents.code_generation.model_generator import ModelGeneratorAgent
from app.agents.code_generation.service_generator import ServiceGeneratorAgent
from app.agents.intent_agent import IntentAgent
from app.agents.code_generation.repository_generator import RepositoryGeneratorAgent
from app.agents.requirements_agent import RequirementsAgent
from app.agents.task_agent import TaskAgent
from app.agents.workflow_agent import WorkflowAgent

from app.schemas.api_generation import APIGenerationResponse
from app.schemas.architecture import ArchitectureResponse
from app.schemas.intent import IntentResponse
from app.schemas.model_generation import ModelGenerationResponse
from app.schemas.repository import RepositoryGenerationResponse
from app.schemas.requirements import RequirementsResponse
from app.schemas.service_generation import ServiceGenerationResponse
from app.schemas.task import TaskResponse
from app.schemas.workflow import WorkflowResponse


class AIOrchestrator:
    """Coordinates all AI engineering agents."""

    def __init__(self):
        self.intent_agent = IntentAgent()
        self.requirements_agent = RequirementsAgent()
        self.architecture_agent = ArchitectureAgent()
        self.workflow_agent = WorkflowAgent()
        self.task_agent = TaskAgent()
        self.model_generator = ModelGeneratorAgent()
        self.repository_generator = RepositoryGeneratorAgent()
        self.service_generator = ServiceGeneratorAgent()
        self.api_generator = APIGeneratorAgent()

    def generate_intent(self, prompt: str) -> IntentResponse:
        return self.intent_agent.analyze(prompt)

    def generate_requirements(self, intent: IntentResponse) -> RequirementsResponse:
        return self.requirements_agent.analyze(intent)

    def generate_architecture(
        self,
        requirements: RequirementsResponse,
    ) -> ArchitectureResponse:
        return self.architecture_agent.analyze(requirements)

    def generate_workflow(
        self,
        architecture: ArchitectureResponse,
    ) -> WorkflowResponse:
        return self.workflow_agent.analyze(architecture)

    def generate_tasks(self, workflow: WorkflowResponse) -> TaskResponse:
        return self.task_agent.analyze(workflow)

    def generate_models(self, tasks: TaskResponse) -> ModelGenerationResponse:
        return self.model_generator.analyze(tasks)

    def generate_repositories(
        self,
        models: ModelGenerationResponse,
    ) -> RepositoryGenerationResponse:
        return self.repository_generator.analyze(models)

    def generate_services(
        self,
        repositories: RepositoryGenerationResponse,
    ) -> ServiceGenerationResponse:
        return self.service_generator.analyze(repositories)

    def generate_apis(
        self,
        services: ServiceGenerationResponse,
    ) -> APIGenerationResponse:
        return self.api_generator.analyze(services)