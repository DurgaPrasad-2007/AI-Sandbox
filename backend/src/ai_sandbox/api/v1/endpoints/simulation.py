"""Simulation management endpoints."""

from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from ....core.database import get_db
from ....core.logging import get_logger
from ....schemas.simulation import SimulationCreate, SimulationResponse, SimulationUpdate
from ....services.simulation import SimulationService

router = APIRouter()
logger = get_logger(__name__)


@router.post("/", response_model=SimulationResponse)
async def create_simulation(
    simulation_data: SimulationCreate,
    db: AsyncSession = Depends(get_db),
) -> SimulationResponse:
    """Create a new simulation."""
    try:
        service = SimulationService(db)
        simulation = await service.create_simulation(simulation_data)
        logger.info("Simulation created", simulation_id=str(simulation.id))
        return simulation
    except Exception as e:
        logger.error("Failed to create simulation", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to create simulation")


@router.get("/", response_model=List[SimulationResponse])
async def list_simulations(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: AsyncSession = Depends(get_db),
) -> List[SimulationResponse]:
    """List all simulations with pagination."""
    try:
        service = SimulationService(db)
        simulations = await service.list_simulations(skip=skip, limit=limit)
        return simulations
    except Exception as e:
        logger.error("Failed to list simulations", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to list simulations")


@router.get("/{simulation_id}", response_model=SimulationResponse)
async def get_simulation(
    simulation_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> SimulationResponse:
    """Get a specific simulation by ID."""
    try:
        service = SimulationService(db)
        simulation = await service.get_simulation(simulation_id)
        if not simulation:
            raise HTTPException(status_code=404, detail="Simulation not found")
        return simulation
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to get simulation", simulation_id=str(simulation_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to get simulation")


@router.put("/{simulation_id}", response_model=SimulationResponse)
async def update_simulation(
    simulation_id: UUID,
    simulation_data: SimulationUpdate,
    db: AsyncSession = Depends(get_db),
) -> SimulationResponse:
    """Update a simulation."""
    try:
        service = SimulationService(db)
        simulation = await service.update_simulation(simulation_id, simulation_data)
        if not simulation:
            raise HTTPException(status_code=404, detail="Simulation not found")
        logger.info("Simulation updated", simulation_id=str(simulation_id))
        return simulation
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to update simulation", simulation_id=str(simulation_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to update simulation")


@router.delete("/{simulation_id}")
async def delete_simulation(
    simulation_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Delete a simulation."""
    try:
        service = SimulationService(db)
        success = await service.delete_simulation(simulation_id)
        if not success:
            raise HTTPException(status_code=404, detail="Simulation not found")
        logger.info("Simulation deleted", simulation_id=str(simulation_id))
        return {"message": "Simulation deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to delete simulation", simulation_id=str(simulation_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to delete simulation")
