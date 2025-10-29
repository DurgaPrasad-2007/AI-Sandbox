"""Simulation service for business logic."""

from datetime import datetime
from typing import List, Optional
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from ..core.logging import get_logger
from ..models.simulation import Simulation
from ..schemas.simulation import SimulationCreate, SimulationUpdate
from .base import BaseService


class SimulationService(BaseService[Simulation, SimulationCreate, SimulationUpdate]):
    """Service for simulation operations."""
    
    def __init__(self, db: AsyncSession) -> None:
        super().__init__(db, Simulation)
    
    async def create_simulation(self, simulation_data: SimulationCreate) -> Simulation:
        """Create a new simulation."""
        self.logger.info("Creating simulation", name=simulation_data.name)
        
        # Set default values
        simulation_dict = simulation_data.model_dump()
        simulation_dict.update({
            "status": "pending",
            "progress": 0.0,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        })
        
        db_obj = Simulation(**simulation_dict)
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        
        self.logger.info("Simulation created", simulation_id=str(db_obj.id))
        return db_obj
    
    async def start_simulation(self, simulation_id: UUID) -> Optional[Simulation]:
        """Start a simulation."""
        simulation = await self.get(simulation_id)
        if not simulation:
            return None
        
        if simulation.status != "pending":
            raise ValueError("Simulation is not in pending status")
        
        simulation.status = "running"
        simulation.started_at = datetime.utcnow()
        simulation.updated_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(simulation)
        
        self.logger.info("Simulation started", simulation_id=str(simulation_id))
        return simulation
    
    async def pause_simulation(self, simulation_id: UUID) -> Optional[Simulation]:
        """Pause a simulation."""
        simulation = await self.get(simulation_id)
        if not simulation:
            return None
        
        if simulation.status != "running":
            raise ValueError("Simulation is not running")
        
        simulation.status = "paused"
        simulation.updated_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(simulation)
        
        self.logger.info("Simulation paused", simulation_id=str(simulation_id))
        return simulation
    
    async def complete_simulation(self, simulation_id: UUID) -> Optional[Simulation]:
        """Complete a simulation."""
        simulation = await self.get(simulation_id)
        if not simulation:
            return None
        
        simulation.status = "completed"
        simulation.progress = 1.0
        simulation.completed_at = datetime.utcnow()
        simulation.updated_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(simulation)
        
        self.logger.info("Simulation completed", simulation_id=str(simulation_id))
        return simulation
    
    async def update_progress(self, simulation_id: UUID, progress: float) -> Optional[Simulation]:
        """Update simulation progress."""
        if not 0.0 <= progress <= 1.0:
            raise ValueError("Progress must be between 0.0 and 1.0")
        
        simulation = await self.get(simulation_id)
        if not simulation:
            return None
        
        simulation.progress = progress
        simulation.updated_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(simulation)
        
        return simulation
