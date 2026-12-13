"""Central API router registration."""

from fastapi import APIRouter

from app.api.routes.health import router as health_router

# Root-level operational routes (e.g. GET /health)
root_router = APIRouter()
root_router.include_router(health_router)

# Versioned API router reserved for future simulation, session, and signaling endpoints
api_router = APIRouter()
