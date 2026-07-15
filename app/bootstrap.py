import logging

from app.data.seed_data import get_seed_deployments
from app.dependencies import deployment_repository

logger = logging.getLogger(__name__)


def initialize_application():
    logger.info("Initializing application...")

    deployments = get_seed_deployments()

    deployment_repository.save_all(deployments)

    logger.info("Loaded %d deployment records.", len(deployments))

    logger.info("Application initialized successfully.")