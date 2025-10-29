"""World state management endpoints."""

from typing import Any, Dict, List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from ....core.database import get_db
from ....core.logging import get_logger
from ....schemas.world_state import WorldStateResponse, WorldStateUpdate
from ....services.world_state import WorldStateService

router = APIRouter()
logger = get_logger(__name__)


@router.get("/", response_model=WorldStateResponse)
async def get_world_state(
    simulation_id: Optional[UUID] = Query(None),
    db: AsyncSession = Depends(get_db),
) -> WorldStateResponse:
    """Get the current world state."""
    try:
        service = WorldStateService(db)
        world_state = await service.get_world_state(simulation_id)
        if not world_state:
            raise HTTPException(status_code=404, detail="World state not found")
        return world_state
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to get world state", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to get world state")


@router.put("/", response_model=WorldStateResponse)
async def update_world_state(
    world_state_data: WorldStateUpdate,
    simulation_id: Optional[UUID] = Query(None),
    db: AsyncSession = Depends(get_db),
) -> WorldStateResponse:
    """Update the world state."""
    try:
        service = WorldStateService(db)
        world_state = await service.update_world_state(world_state_data, simulation_id)
        logger.info("World state updated", simulation_id=str(simulation_id))
        return world_state
    except Exception as e:
        logger.error("Failed to update world state", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to update world state")


@router.get("/history", response_model=List[WorldStateResponse])
async def get_world_state_history(
    simulation_id: Optional[UUID] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: AsyncSession = Depends(get_db),
) -> List[WorldStateResponse]:
    """Get world state history."""
    try:
        service = WorldStateService(db)
        history = await service.get_world_state_history(
            simulation_id=simulation_id,
            skip=skip,
            limit=limit
        )
        return history
    except Exception as e:
        logger.error("Failed to get world state history", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to get world state history")


@router.post("/reset")
async def reset_world_state(
    simulation_id: Optional[UUID] = Query(None),
    db: AsyncSession = Depends(get_db),
) -> Dict[str, Any]:
    """Reset the world state to initial values."""
    try:
        service = WorldStateService(db)
        await service.reset_world_state(simulation_id)
        logger.info("World state reset", simulation_id=str(simulation_id))
        return {"message": "World state reset successfully"}
    except Exception as e:
        logger.error("Failed to reset world state", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to reset world state")
