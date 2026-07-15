from app.database.database import InMemoryDatabase
from app.models.deployment import Deployment
from app.models.deployment_status import DeploymentStatus


class DeploymentRepository:

    def __init__(self, database: InMemoryDatabase):
        self.database = database

    def get_deployments(
        self,
        service: str | None = None,
        status: DeploymentStatus | None = None,
        offset: int = 0,
        limit: int = 10,
    ) -> tuple[list[Deployment], int]:
        deployments = self.database.deployments

        if service:
            deployments = [
                deployment
                for deployment in deployments
                if deployment.service == service
            ]

        if status:
            deployments = [
                deployment
                for deployment in deployments
                if deployment.status == status
            ]

        # Store total count before pagination
        total_count = len(deployments)

        # Apply pagination
        paginated_deployments = deployments[
            offset: offset + limit
        ]

        return paginated_deployments, total_count

    def get_by_id(self, deployment_id: str) -> Deployment | None:
        for deployment in self.database.deployments:
            if deployment.id == deployment_id:
                return deployment
        return None

    def save(self, deployment: Deployment) -> None:
        self.database.deployments.append(deployment)

    def save_all(self, deployments: list[Deployment]) -> None:
        self.database.deployments.extend(deployments)