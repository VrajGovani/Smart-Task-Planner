"""
Smart Task Planner - Main Application Entry Point

A sophisticated AI-powered task planning system built with FastAPI.
Features intelligent goal analysis, task breakdown, and timeline optimization.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from contextlib import asynccontextmanager
import structlog

from app.core.config import settings
from app.api.v1.router import api_router
from app.core.database import init_db
from app.core.logging_config import setup_logging

# Setup structured logging
setup_logging()
logger = structlog.get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler for startup and shutdown events."""
    # Startup
    logger.info("🚀 Starting Smart Task Planner API")
    await init_db()
    logger.info("✅ Database initialized")
    
    yield
    
    # Shutdown
    logger.info("🛑 Shutting down Smart Task Planner API")


app = FastAPI(
    title="Smart Task Planner API",
    description="""
    ## 🎯 AI-Powered Task Planning & Timeline Generation
    
    Transform your goals into actionable, time-bound tasks with intelligent AI reasoning.
    
    ### Key Features:
    - **Intelligent Goal Analysis**: Advanced LLM-powered goal breakdown
    - **Smart Task Generation**: Context-aware task creation with dependencies
    - **Timeline Optimization**: ML-based scheduling and deadline estimation
    - **Progress Tracking**: Real-time project monitoring and analytics
    - **Export Capabilities**: Multiple format support (PDF, CSV, JSON)
    
    ### AI Integration:
    - GPT-4 Turbo for sophisticated reasoning
    - Custom prompt engineering for optimal results
    - Multi-step validation and refinement
    
    Built with ❤️ using FastAPI, SQLAlchemy, and OpenAI
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
    contact={
        "name": "Smart Task Planner Team",
        "email": "contact@smarttaskplanner.com",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
)

# Security middleware
app.add_middleware(
    TrustedHostMiddleware, 
    allowed_hosts=settings.ALLOWED_HOSTS
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix="/api/v1")


@app.get("/", tags=["Health"])
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Smart Task Planner API",
        "version": "1.0.0",
        "status": "operational",
        "docs": "/docs",
        "features": [
            "AI-Powered Goal Analysis",
            "Intelligent Task Breakdown",
            "Timeline Optimization",
            "Progress Tracking",
            "Export Capabilities"
        ]
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint for monitoring."""
    return {
        "status": "healthy",
        "timestamp": "2024-01-15T10:00:00Z",
        "version": "1.0.0"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_config=None  # Use our custom logging
    )