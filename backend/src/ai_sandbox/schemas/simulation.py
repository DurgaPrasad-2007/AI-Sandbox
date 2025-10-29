"""Simulation-related schemas."""

from datetime import datetime
from enum import Enum
from typing import Any, Dict, Optional
from uuid import UUID

from pydantic import Field, validator

from .base import BaseResponse, BaseSchema, PaginationParams


class SimulationStatus(str, Enum):
    """Simulation status enumeration."""
    
    PENDING = "pending"
    RUNNING = "running"
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class SimulationCreate(BaseSchema):
    """Schema for creating a simulation."""
    
    name: str = Field(..., min_length=1, max_length=255, description="Simulation name")
    description: Optional[str] = Field(None, max_length=1000, description="Simulation description")
    config: Dict[str, Any] = Field(default_factory=dict, description="Simulation configuration")
    max_duration: Optional[int] = Field(None, gt=0, description="Maximum duration in seconds")
    
    @validator("name")
    def validate_name(cls, v: str) -> str:
        """Validate simulation name."""
        if not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip()


class SimulationUpdate(BaseSchema):
    """Schema for updating a simulation."""
    
    name: Optional[str] = Field(None, min_length=1, max_length=255, description="Simulation name")
    description: Optional[str] = Field(None, max_length=1000, description="Simulation description")
    config: Optional[Dict[str, Any]] = Field(None, description="Simulation configuration")
    status: Optional[SimulationStatus] = Field(None, description="Simulation status")
    max_duration: Optional[int] = Field(None, gt=0, description="Maximum duration in seconds")
    
    @validator("name")
    def validate_name(cls, v: Optional[str]) -> Optional[str]:
        """Validate simulation name."""
        if v is not None and not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip() if v else None


class SimulationResponse(BaseResponse):
    """Schema for simulation response."""
    
    name: str = Field(..., description="Simulation name")
    description: Optional[str] = Field(None, description="Simulation description")
    status: SimulationStatus = Field(..., description="Simulation status")
    config: Dict[str, Any] = Field(default_factory=dict, description="Simulation configuration")
    max_duration: Optional[int] = Field(None, description="Maximum duration in seconds")
    started_at: Optional[datetime] = Field(None, description="Start timestamp")
    completed_at: Optional[datetime] = Field(None, description="Completion timestamp")
    progress: float = Field(0.0, ge=0.0, le=1.0, description="Simulation progress (0.0 to 1.0)")


class SimulationListParams(PaginationParams):
    """Parameters for listing simulations."""
    
    status: Optional[SimulationStatus] = Field(None, description="Filter by status")
    name: Optional[str] = Field(None, description="Filter by name (partial match)")
    created_after: Optional[datetime] = Field(None, description="Filter by creation date")
    created_before: Optional[datetime] = Field(None, description="Filter by creation date")
