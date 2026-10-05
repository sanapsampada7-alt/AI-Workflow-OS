from enum import Enum


class ArtifactType(str, Enum):
    INTENT = "intent"
    REQUIREMENTS = "requirements"
    ARCHITECTURE = "architecture"
    WORKFLOW = "workflow"
    TASKS = "tasks"
    MODELS = "models"
    REPOSITORIES = "repositories"
    SERVICES = "services"
    APIS = "apis"
    FRONTEND = "frontend"
    DOCKER = "docker"