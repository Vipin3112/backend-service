from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from app.config.settings import settings

from app.bootstrap import initialize_application

from app.logging_config import configure_logging

from app.api.deployments import router as deployment_router


from app.handlers.exception_handlers import (
    deployment_not_found_handler,
    validation_exception_handler,
)

from app.exceptions.deployment_exception import (
    DeploymentNotFoundException,
)

configure_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):

    initialize_application()

    yield

    print("Shutting down application...")


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
)

app.include_router(deployment_router)

app.add_exception_handler(
    DeploymentNotFoundException,
    deployment_not_found_handler,
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler,
)

@app.get("/")
def home():
    return {"message": "Backend Service is running"}