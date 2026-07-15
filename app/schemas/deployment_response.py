from datetime import datetime

from pydantic import BaseModel

from app.models.deployment_status import DeploymentStatus


class DeploymentResponse(BaseModel):
    id: str
    service: str
    status: DeploymentStatus
    duration: int
    timestamp: datetime
    commit_sha: str