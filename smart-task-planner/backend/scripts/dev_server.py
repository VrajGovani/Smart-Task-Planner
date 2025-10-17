#!/usr/bin/env python3
"""
Development server startup script with auto-reload and enhanced logging
"""

import os
import sys
import asyncio
import uvicorn
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.config import settings
from app.core.logging_config import setup_logging


def main():
    """Start the development server."""
    
    # Setup logging
    setup_logging()
    
    print("🚀 Starting Smart Task Planner Development Server")
    print(f"📍 Environment: {'Development' if settings.DEBUG else 'Production'}")
    print(f"🔗 API Documentation: http://localhost:8000/docs")
    print(f"📊 Health Check: http://localhost:8000/health")
    print("-" * 50)
    
    # Configure uvicorn
    config = uvicorn.Config(
        app="main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        reload_dirs=["app"],
        reload_includes=["*.py"],
        log_level=settings.LOG_LEVEL.lower(),
        access_log=True,
        use_colors=True,
    )
    
    # Start server
    server = uvicorn.Server(config)
    try:
        server.run()
    except KeyboardInterrupt:
        print("\n👋 Shutting down Smart Task Planner...")


if __name__ == "__main__":
    main()