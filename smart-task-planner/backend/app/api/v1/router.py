"""
API Router Configuration

Main router that includes all API endpoint modules for v1 of the API.
"""

from fastapi import APIRouter

from app.api.v1.endpoints import goals, tasks, ai, export

api_router = APIRouter()

# Include endpoint routers
api_router.include_router(goals.router, prefix="/goals", tags=["Goals"])
api_router.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])
api_router.include_router(ai.router, prefix="/ai", tags=["AI Services"])
api_router.include_router(export.router, prefix="/export", tags=["Export"])