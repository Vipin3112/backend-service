import math
from fastapi import APIRouter, Depends, HTTPException, Query

from app.dependencies import get_deployment_service
from app.models.deployment_status import DeploymentStatus
from app.services.deployment_service import DeploymentService
from app.schemas.deployment_response import DeploymentResponse
from app.mappers.deployment_mapper import DeploymentMapper
from app.schemas.pagination import PaginationMetadata
from app.schemas.api_response import APIResponse
from app.config.settings import settings
from app.exceptions.deployment_exception import (
    DeploymentNotFoundException,
)

router = APIRouter(
    prefix="/deployments",
    tags=["Deployments"]
)


@router.get("", response_model=APIResponse[list[DeploymentResponse]],)
def get_deployments(
    service: str | None = None,
    status: DeploymentStatus | None = None,
    page: int = Query(
        default=1,
        ge=1,
        description="Page number starting from 1",
    ),
    page_size: int = Query(
        default=settings.default_page_size,
        ge=1,
        le=settings.max_page_size,
        description="Number of records per page",
    ),
    deployment_service: DeploymentService = Depends(get_deployment_service),
):
    offset = (page - 1) * page_size
    deployments, total_count = deployment_service.get_deployments(
        service=service,
        status=status,
        offset=offset,
        limit=page_size,
    )

    response = DeploymentMapper.to_response_list(deployments)

    metadata = PaginationMetadata(
        page=page,
        page_size=page_size,
        total_items=total_count,
        total_pages=math.ceil(
            total_count / page_size
        ),
    )

    return APIResponse(
        success=True,
        message="Deployments fetched successfully",
        data=response,
        metadata=metadata,
    )

@router.get("/{deployment_id}", response_model=APIResponse[DeploymentResponse],)
def get_deployment(
    deployment_id: str,
    deployment_service: DeploymentService = Depends(get_deployment_service),
):
    deployment = deployment_service.get_deployment_by_id(deployment_id)

    if deployment is None:
        raise DeploymentNotFoundException(
            deployment_id
        )

    return APIResponse(
        success=True,
        message="Deployment fetched successfully",
        data=DeploymentMapper.to_response(deployment),
    )