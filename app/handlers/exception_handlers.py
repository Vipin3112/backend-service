from fastapi import Request
from fastapi.exceptions import RequestValidationError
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


def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
):
    first_error = exc.errors()[0]
    field = ".".join(str(part) for part in first_error["loc"])

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": f"Invalid value for '{field}': {first_error['msg']}",
            "data": None,
        },
    )