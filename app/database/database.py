from app.models.deployment import Deployment


class InMemoryDatabase:

    def __init__(self):
        self.deployments: list[Deployment] = []