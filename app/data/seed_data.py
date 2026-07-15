import random
import uuid
from datetime import datetime, timedelta, timezone

from app.models.deployment import Deployment
from app.models.deployment_status import DeploymentStatus

# Makes the generated data deterministic across runs
random.seed(42)

SERVICES = [
    "billing-api",
    "payment-api",
    "auth-service",
    "notification-service",
    "user-service",
]

STATUS_WEIGHTS = [
    (DeploymentStatus.SUCCESS, 70),
    (DeploymentStatus.FAILED, 15),
    (DeploymentStatus.RUNNING, 8),
    (DeploymentStatus.CANCELLED, 7),
]


def get_seed_deployments() -> list[Deployment]:
    deployments = []
    now = datetime.now(timezone.utc)

    for i in range(50):
        service = SERVICES[i % len(SERVICES)]

        status = random.choices(
            population=[status for status, _ in STATUS_WEIGHTS],
            weights=[weight for _, weight in STATUS_WEIGHTS],
            k=1,
        )[0]

        # Generate a few intentionally slow deployments
        if i in [8, 24, 41]:
            duration = random.randint(1800, 2500)
        else:
            duration = random.randint(120, 600)

        timestamp = now - timedelta(
            days=random.randint(0, 30),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59),
        )

        deployment = Deployment(
            id=f"deploy_{i + 1}",
            service=service,
            status=status,
            duration=duration,
            timestamp=timestamp,
            commit_sha=uuid.uuid4().hex[:7],
        )

        deployments.append(deployment)

    return deployments