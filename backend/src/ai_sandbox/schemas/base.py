"""Base schemas and common types."""

from datetime import datetime
from typing import Any, Dict, Optional
from uuid import UUID

from pydantic import BaseModel, Field


class BaseSchema(BaseModel):
    """Base schema with common configuration."""
    
    model_config = {
        "from_attributes": True,
        "json_encoders": {
            datetime: lambda v: v.isoformat(),
        },
    }


class TimestampMixin(BaseSchema):
    """Mixin for schemas that include timestamps."""
    
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")


class IDMixin(BaseSchema):
    """Mixin for schemas that include an ID."""
    
    id: UUID = Field(..., description="Unique identifier")


class BaseResponse(BaseSchema, IDMixin, TimestampMixin):
    """Base response schema with common fields."""
    pass


class PaginationParams(BaseSchema):
    """Pagination parameters."""
    
    skip: int = Field(0, ge=0, description="Number of items to skip")
    limit: int = Field(100, ge=1, le=1000, description="Maximum number of items to return")


class PaginatedResponse(BaseSchema):
    """Paginated response wrapper."""
    
    items: list[Any] = Field(..., description="List of items")
    total: int = Field(..., description="Total number of items")
    skip: int = Field(..., description="Number of items skipped")
    limit: int = Field(..., description="Maximum number of items returned")
    has_next: bool = Field(..., description="Whether there are more items")
    has_prev: bool = Field(..., description="Whether there are previous items")


class ErrorResponse(BaseSchema):
    """Error response schema."""
    
    error: str = Field(..., description="Error message")
    details: Optional[Dict[str, Any]] = Field(None, description="Additional error details")
    status_code: int = Field(..., description="HTTP status code")
