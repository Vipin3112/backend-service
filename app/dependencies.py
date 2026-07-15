from app.database.database import InMemoryDatabase
from app.repositories.deployment_repository import DeploymentRepository
from app.services.deployment_service import DeploymentService

database = InMemoryDatabase()

deployment_repository = DeploymentRepository(database)

deployment_service = DeploymentService(deployment_repository)


def get_deployment_service() -> DeploymentService:
    return deployment_service