from app.models.deployment import Deployment
from app.repositories.deployment_repository import DeploymentRepository
from app.models.deployment_status import DeploymentStatus


class DeploymentService:

    def __init__(self, repository: DeploymentRepository):
        self.repository = repository

    def get_deployments(self,
        service: str | None = None,
        status: DeploymentStatus | None = None,
        offset: int = 0,
        limit: int = 10,
    ) -> tuple[list[Deployment], int]:

        return self.repository.get_deployments(
            service=service,
            status=status,
            offset=offset,
            limit=limit,
        )

    def get_deployment_by_id(self, deployment_id: str) -> Deployment | None:
        return self.repository.get_by_id(deployment_id)