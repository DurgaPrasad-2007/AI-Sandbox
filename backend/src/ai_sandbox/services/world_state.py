"""World state service for business logic."""

from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from ..core.logging import get_logger
from ..models.world_state import WorldState
from ..schemas.world_state import WorldStateUpdate
from .base import BaseService


class WorldStateService(BaseService[WorldState, WorldStateUpdate, WorldStateUpdate]):
    """Service for world state operations."""
    
    def __init__(self, db: AsyncSession) -> None:
        super().__init__(db, WorldState)
    
    async def get_world_state(self, simulation_id: Optional[UUID] = None) -> Optional[WorldState]:
        """Get the current active world state."""
        filters = {"is_active": True}
        if simulation_id:
            filters["simulation_id"] = simulation_id
        
        world_states = await self.list(filters=filters, limit=1)
        return world_states[0] if world_states else None
    
    async def update_world_state(
        self,
        world_state_data: WorldStateUpdate,
        simulation_id: Optional[UUID] = None,
    ) -> WorldState:
        """Update the world state."""
        self.logger.info("Updating world state", simulation_id=str(simulation_id))
        
        # Get current active state
        current_state = await self.get_world_state(simulation_id)
        
        # Deactivate current state if it exists
        if current_state:
            current_state.is_active = False
            current_state.updated_at = datetime.utcnow()
        
        # Create new state
        new_version = (current_state.version + 1) if current_state else 1
        
        world_state_dict = world_state_data.model_dump(exclude_unset=True)
        world_state_dict.update({
            "simulation_id": simulation_id,
            "version": new_version,
            "is_active": True,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        })
        
        # Merge with current state if updating
        if current_state:
            world_state_dict.update({
                "entities": world_state_dict.get("entities", current_state.entities),
                "environment": world_state_dict.get("environment", current_state.environment),
                "rules": world_state_dict.get("rules", current_state.rules),
                "metadata": world_state_dict.get("metadata", current_state.metadata),
            })
        
        db_obj = WorldState(**world_state_dict)
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        
        self.logger.info("World state updated", world_state_id=str(db_obj.id))
        return db_obj
    
    async def get_world_state_history(
        self,
        simulation_id: Optional[UUID] = None,
        skip: int = 0,
        limit: int = 100,
    ) -> List[WorldState]:
        """Get world state history."""
        filters = {}
        if simulation_id:
            filters["simulation_id"] = simulation_id
        
        return await self.list(filters=filters, skip=skip, limit=limit)
    
    async def reset_world_state(self, simulation_id: Optional[UUID] = None) -> WorldState:
        """Reset world state to initial values."""
        self.logger.info("Resetting world state", simulation_id=str(simulation_id))
        
        # Deactivate current state
        current_state = await self.get_world_state(simulation_id)
        if current_state:
            current_state.is_active = False
            current_state.updated_at = datetime.utcnow()
        
        # Create new initial state
        initial_state = WorldState(
            simulation_id=simulation_id,
            entities={},
            environment={},
            rules={},
            metadata={},
            version=1,
            is_active=True,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        
        self.db.add(initial_state)
        await self.db.commit()
        await self.db.refresh(initial_state)
        
        self.logger.info("World state reset", world_state_id=str(initial_state.id))
        return initial_state
    
    async def get_deltas(
        self,
        from_version: int,
        to_version: int,
        simulation_id: Optional[UUID] = None,
    ) -> List[Dict[str, Any]]:
        """Get world state deltas between versions."""
        # This would implement delta calculation logic
        # For now, return empty list
        return []
