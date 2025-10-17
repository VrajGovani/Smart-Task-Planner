#!/usr/bin/env python3
"""
Database initialization script for Smart Task Planner

This script sets up the database, runs migrations, and optionally
seeds with sample data for development.
"""

import asyncio
import sys
import logging
from pathlib import Path
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.config import settings
from app.core.database import Base
from app.models import *  # Import all models

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def create_database():
    """Create database tables."""
    logger.info("Creating database tables...")
    
    engine = create_async_engine(
        settings.DATABASE_URL,
        echo=True,
        pool_pre_ping=True
    )
    
    async with engine.begin() as conn:
        # Drop all tables (for development)
        await conn.run_sync(Base.metadata.drop_all)
        
        # Create all tables
        await conn.run_sync(Base.metadata.create_all)
    
    await engine.dispose()
    logger.info("✅ Database tables created successfully!")


async def seed_sample_data():
    """Seed database with sample data for development."""
    logger.info("Seeding sample data...")
    
    engine = create_async_engine(settings.DATABASE_URL)
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    
    async with async_session() as session:
        from datetime import datetime, timedelta
        from app.models import Goal, GoalStatus
        
        # Sample goals
        sample_goals = [
            Goal(
                title="Launch Mobile App",
                description="Develop and launch a mobile application for task management",
                target_date=datetime.now() + timedelta(days=90),
                complexity_level=8,
                status=GoalStatus.ACTIVE,
                ai_analysis={
                    "estimated_duration_weeks": 12,
                    "complexity_factors": ["Mobile development", "API integration", "User testing"],
                    "success_probability": 85
                }
            ),
            Goal(
                title="Organize Team Workshop",
                description="Plan and execute a 2-day team building workshop",
                target_date=datetime.now() + timedelta(days=30),
                complexity_level=5,
                status=GoalStatus.DRAFT
            ),
            Goal(
                title="Complete Machine Learning Course",
                description="Finish the advanced ML certification course",
                target_date=datetime.now() + timedelta(days=180),
                complexity_level=7,
                status=GoalStatus.ACTIVE
            )
        ]
        
        for goal in sample_goals:
            session.add(goal)
        
        await session.commit()
        logger.info(f"✅ Added {len(sample_goals)} sample goals")
        
        # Add sample tasks for the first goal
        from app.models import Task, Priority, TaskStatus
        
        sample_tasks = [
            Task(
                goal_id=sample_goals[0].id,
                title="Project Planning & Requirements",
                description="Define project scope, requirements, and technical specifications",
                estimated_hours=16.0,
                priority=Priority.HIGH,
                status=TaskStatus.COMPLETED,
                completion_percentage=100,
                ai_generated=True
            ),
            Task(
                goal_id=sample_goals[0].id,  
                title="UI/UX Design",
                description="Create wireframes, mockups, and design system",
                estimated_hours=24.0,
                priority=Priority.HIGH,
                status=TaskStatus.IN_PROGRESS,
                completion_percentage=60,
                ai_generated=True
            ),
            Task(
                goal_id=sample_goals[0].id,
                title="Backend API Development",
                description="Develop REST API endpoints and database schema",
                estimated_hours=40.0,
                priority=Priority.CRITICAL,
                status=TaskStatus.NOT_STARTED,
                ai_generated=True
            ),
            Task(
                goal_id=sample_goals[0].id,
                title="Mobile App Development",
                description="Build React Native mobile application",
                estimated_hours=60.0,
                priority=Priority.CRITICAL,
                status=TaskStatus.NOT_STARTED,
                ai_generated=True
            ),
            Task(
                goal_id=sample_goals[0].id,
                title="Testing & Quality Assurance",
                description="Comprehensive testing including unit, integration, and user testing",
                estimated_hours=20.0,
                priority=Priority.MEDIUM,
                status=TaskStatus.NOT_STARTED,
                ai_generated=True
            )
        ]
        
        for task in sample_tasks:
            session.add(task)
        
        await session.commit()
        logger.info(f"✅ Added {len(sample_tasks)} sample tasks")
        
        # Add sample dependencies
        from app.models import TaskDependency, DependencyType
        
        sample_dependencies = [
            TaskDependency(
                predecessor_id=sample_tasks[0].id,  # Planning
                successor_id=sample_tasks[1].id,    # UI/UX
                dependency_type=DependencyType.FINISH_TO_START,
                ai_generated=True
            ),
            TaskDependency(
                predecessor_id=sample_tasks[1].id,  # UI/UX
                successor_id=sample_tasks[3].id,    # Mobile App
                dependency_type=DependencyType.FINISH_TO_START,
                ai_generated=True
            ),
            TaskDependency(
                predecessor_id=sample_tasks[2].id,  # Backend
                successor_id=sample_tasks[3].id,    # Mobile App
                dependency_type=DependencyType.FINISH_TO_START,
                ai_generated=True
            ),
            TaskDependency(
                predecessor_id=sample_tasks[3].id,  # Mobile App
                successor_id=sample_tasks[4].id,    # Testing
                dependency_type=DependencyType.FINISH_TO_START,
                ai_generated=True
            )
        ]
        
        for dependency in sample_dependencies:
            session.add(dependency)
        
        await session.commit()
        logger.info(f"✅ Added {len(sample_dependencies)} sample dependencies")
    
    await engine.dispose()
    logger.info("✅ Sample data seeded successfully!")


async def main():
    """Main initialization function."""
    try:
        await create_database()
        
        # Ask if user wants sample data
        response = input("\n🤔 Would you like to seed sample data for development? (y/N): ")
        if response.lower() in ['y', 'yes']:
            await seed_sample_data()
        
        logger.info("\n🎉 Database initialization completed successfully!")
        logger.info("You can now start the application with: uvicorn main:app --reload")
        
    except Exception as e:
        logger.error(f"❌ Database initialization failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())