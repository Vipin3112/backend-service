from typing import Generic, TypeVar

from pydantic import BaseModel

from app.schemas.pagination import PaginationMetadata


T = TypeVar("T")


class APIResponse(BaseModel, Generic[T]):
    success: bool
    message: str
    data: T | None = None
    metadata: PaginationMetadata | None = None