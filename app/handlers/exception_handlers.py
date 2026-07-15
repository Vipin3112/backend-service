from fastapi import Request
from fastapi.responses import JSONResponse

from app.exceptions.deployment_exception import (
    DeploymentNotFoundException,
)


def deployment_not_found_handler(
    request: Request,
    exc: DeploymentNotFoundException,
):
    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "message": str(exc),
            "data": None,
        },
    )