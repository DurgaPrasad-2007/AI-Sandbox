"""World state database models."""

from typing import Optional
from uuid import UUID, uuid4

from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.dialects.postgresql import JSON, UUID as PostgresUUID
from sqlalchemy.sql import func

from ..core.database import Base


class WorldState(Base):
    """World state database model."""
    
    __tablename__ = "world_states"
    
    id = Column(PostgresUUID(as_uuid=True), primary_key=True, default=uuid4)
    simulation_id = Column(PostgresUUID(as_uuid=True), nullable=True, index=True)
    entities = Column(JSON, nullable=False, default=dict)
    environment = Column(JSON, nullable=False, default=dict)
    rules = Column(JSON, nullable=False, default=dict)
    metadata = Column(JSON, nullable=False, default=dict)
    version = Column(Integer, nullable=False, default=1)
    is_active = Column(String(10), nullable=False, default="true", index=True)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())
    
    def __repr__(self) -> str:
        return f"<WorldState(id={self.id}, simulation_id={self.simulation_id}, version={self.version})>"
