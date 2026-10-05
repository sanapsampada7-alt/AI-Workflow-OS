
from app.agents.architecture_agent import ArchitectureAgent
from app.agents.intent_agent import IntentAgent
from app.agents.requirements_agent import RequirementsAgent
from app.agents.workflow_agent import WorkflowAgent
from app.agents.task_agent import TaskAgent
from app.agents.model_generator import ModelGenerator



class AIPipeline:
    """Coordinates the AI agents to generate software artifacts."""

    def __init__(self):
        self.intent_agent = IntentAgent()
        self.requirements_agent = RequirementsAgent()
        self.architecture_agent = ArchitectureAgent()
        self.workflow_agent = WorkflowAgent()
        self.task_agent = TaskAgent()
        self.model_generator = ModelGenerator()

    def generate_intent(self, prompt: str):
        """Generate project intent."""
        return self.intent_agent.analyze(prompt)

    def generate_requirements(self, prompt: str):
        """Generate project requirements."""
        intent = self.intent_agent.analyze(prompt)
        return self.requirements_agent.analyze(intent)

    def generate_architecture(self, prompt: str):
        """Generate complete software architecture."""
        intent = self.intent_agent.analyze(prompt)
        requirements = self.requirements_agent.analyze(intent)
        return self.architecture_agent.analyze(requirements)
    
    def generate_workflow(self, prompt: str):
        """Generate complete software architecture."""
        intent = self.intent_agent.analyze(prompt)
        requirements = self.requirements_agent.analyze(intent)
        architecture = self.architecture_agent.analyze(requirements)
        return self.workflow_agent.analyze(architecture)
    
    def generate_tasks(self, prompt: str):
        """Generate complete software architecture."""
        intent = self.intent_agent.analyze(prompt)
        requirements = self.requirements_agent.analyze(intent)
        architecture = self.architecture_agent.analyze(requirements)
        workflow = self.workflow_agent.analyze(architecture)
        return self.task_agent.analyze(workflow)
    
    def generate_models(self, prompt: str):
        """Generate complete software architecture."""
        intent = self.intent_agent.analyze(prompt)
        requirements = self.requirements_agent.analyze(intent)
        architecture = self.architecture_agent.analyze(requirements)
        workflow = self.workflow_agent.analyze(architecture)
        tasks = self.task_agent.analyze(workflow)
        return self.model_generator.analyze(tasks)
    