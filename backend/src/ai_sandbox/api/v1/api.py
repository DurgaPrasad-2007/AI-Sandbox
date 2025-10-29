"""API v1 router configuration."""

from fastapi import APIRouter

from .endpoints import health, simulation, world_state

api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(simulation.router, prefix="/simulation", tags=["simulation"])
api_router.include_router(world_state.router, prefix="/world-state", tags=["world-state"])
