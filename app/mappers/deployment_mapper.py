from app.models.deployment import Deployment
from app.schemas.deployment_response import DeploymentResponse


class DeploymentMapper:

    @staticmethod
    def to_response(deployment: Deployment) -> DeploymentResponse:
        return DeploymentResponse(
            id=deployment.id,
            service=deployment.service,
            status=deployment.status,
            duration=deployment.duration,
            timestamp=deployment.timestamp,
            commit_sha=deployment.commit_sha,
        )

    @staticmethod
    def to_response_list(
        deployments: list[Deployment],
    ) -> list[DeploymentResponse]:
        return [
            DeploymentMapper.to_response(deployment)
            for deployment in deployments
        ]