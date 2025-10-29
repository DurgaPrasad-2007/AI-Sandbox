"""World state-related schemas."""

from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID

from pydantic import Field, validator

from .base import BaseResponse, BaseSchema, PaginationParams


class WorldStateUpdate(BaseSchema):
    """Schema for updating world state."""
    
    entities: Optional[Dict[str, Any]] = Field(None, description="World entities")
    environment: Optional[Dict[str, Any]] = Field(None, description="Environment state")
    rules: Optional[Dict[str, Any]] = Field(None, description="World rules")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata")
    
    @validator("entities", "environment", "rules", "metadata")
    def validate_dict_fields(cls, v: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
        """Validate dictionary fields."""
        if v is not None and not isinstance(v, dict):
            raise ValueError("Must be a dictionary")
        return v


class WorldStateResponse(BaseResponse):
    """Schema for world state response."""
    
    simulation_id: Optional[UUID] = Field(None, description="Associated simulation ID")
    entities: Dict[str, Any] = Field(default_factory=dict, description="World entities")
    environment: Dict[str, Any] = Field(default_factory=dict, description="Environment state")
    rules: Dict[str, Any] = Field(default_factory=dict, description="World rules")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")
    version: int = Field(..., ge=1, description="World state version")
    is_active: bool = Field(True, description="Whether this is the active world state")


class WorldStateHistoryParams(PaginationParams):
    """Parameters for world state history."""
    
    simulation_id: Optional[UUID] = Field(None, description="Filter by simulation ID")
    from_version: Optional[int] = Field(None, ge=1, description="Filter from version")
    to_version: Optional[int] = Field(None, ge=1, description="Filter to version")
    active_only: bool = Field(False, description="Only return active states")


class DeltaSchema(BaseSchema):
    """Schema for world state deltas (changes)."""
    
    entity_id: str = Field(..., description="Entity identifier")
    field: str = Field(..., description="Field that changed")
    old_value: Any = Field(..., description="Previous value")
    new_value: Any = Field(..., description="New value")
    change_type: str = Field(..., description="Type of change (create, update, delete)")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Change timestamp")


class WorldStateDeltaResponse(BaseResponse):
    """Schema for world state delta response."""
    
    simulation_id: Optional[UUID] = Field(None, description="Associated simulation ID")
    world_state_id: UUID = Field(..., description="World state ID")
    deltas: List[DeltaSchema] = Field(default_factory=list, description="List of changes")
    from_version: int = Field(..., ge=1, description="Source version")
    to_version: int = Field(..., ge=1, description="Target version")
