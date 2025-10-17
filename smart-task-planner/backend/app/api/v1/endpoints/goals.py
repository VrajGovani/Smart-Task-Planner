"""
Goals API Endpoints

RESTful API endpoints for goal management including AI-powered
goal analysis and task generation.
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from uuid import UUID
import structlog

from app.core.database import get_db
from app.models import Goal, Task, GoalStatus
from app.services.ai_service import ai_service
from app.api.v1.schemas.goal_schemas import (
    GoalCreate, GoalUpdate, GoalResponse, GoalDetailResponse
)

logger = structlog.get_logger(__name__)
router = APIRouter()


@router.post("/", response_model=GoalDetailResponse, status_code=201)
async def create_goal(
    goal_data: GoalCreate,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    """
    Create a new goal with AI-powered analysis and task generation.
    
    This endpoint:
    1. Creates a new goal in the database
    2. Triggers AI analysis in the background
    3. Generates intelligent task breakdown
    4. Returns the goal with initial analysis
    """
    try:
        # Create goal in database
        goal = Goal(
            title=goal_data.title,
            description=goal_data.description,
            target_date=goal_data.target_date,
            complexity_level=goal_data.complexity_level,
            status=GoalStatus.DRAFT
        )
        
        db.add(goal)
        await db.commit()
        await db.refresh(goal)
        
        logger.info("Goal created", goal_id=str(goal.id), title=goal.title)
        
        # Trigger AI analysis in background
        background_tasks.add_task(
            process_goal_with_ai,
            goal_id=goal.id,
            db_url=str(db.bind.url)
        )
        
        # Return goal with empty tasks for now
        return GoalDetailResponse(
            id=goal.id,
            title=goal.title,
            description=goal.description,
            target_date=goal.target_date,
            complexity_level=goal.complexity_level,
            status=goal.status,
            progress_percentage=goal.progress_percentage,
            ai_analysis=goal.ai_analysis,
            tasks=[],
            created_at=goal.created_at,
            updated_at=goal.updated_at
        )
        
    except Exception as e:
        logger.error("Failed to create goal", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to create goal")


@router.get("/", response_model=List[GoalResponse])
async def list_goals(
    skip: int = 0,
    limit: int = 100,
    status: Optional[GoalStatus] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    List all goals with optional filtering by status.
    
    Supports pagination and status filtering for efficient goal management.
    """
    try:
        query = select(Goal)
        
        if status:
            query = query.where(Goal.status == status)
        
        query = query.offset(skip).limit(limit).order_by(Goal.created_at.desc())
        
        result = await db.execute(query)
        goals = result.scalars().all()
        
        return [
            GoalResponse(
                id=goal.id,
                title=goal.title,
                description=goal.description,
                target_date=goal.target_date,
                complexity_level=goal.complexity_level,
                status=goal.status,
                progress_percentage=goal.progress_percentage,
                created_at=goal.created_at,
                updated_at=goal.updated_at
            )
            for goal in goals
        ]
        
    except Exception as e:
        logger.error("Failed to list goals", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to retrieve goals")


@router.get("/{goal_id}", response_model=GoalDetailResponse)
async def get_goal(
    goal_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """
    Get detailed information about a specific goal including tasks.
    
    Returns comprehensive goal data with all associated tasks,
    AI analysis results, and progress metrics.
    """
    try:
        # Get goal with tasks
        query = select(Goal).where(Goal.id == goal_id)
        result = await db.execute(query)
        goal = result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        # Get associated tasks
        task_query = select(Task).where(Task.goal_id == goal_id)
        task_result = await db.execute(task_query)
        tasks = task_result.scalars().all()
        
        return GoalDetailResponse(
            id=goal.id,
            title=goal.title,
            description=goal.description,
            target_date=goal.target_date,
            complexity_level=goal.complexity_level,
            status=goal.status,
            progress_percentage=goal.progress_percentage,
            ai_analysis=goal.ai_analysis,
            tasks=[task.to_dict() for task in tasks],
            created_at=goal.created_at,
            updated_at=goal.updated_at
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to get goal", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to retrieve goal")


@router.put("/{goal_id}", response_model=GoalResponse)
async def update_goal(
    goal_id: UUID,
    goal_update: GoalUpdate,
    db: AsyncSession = Depends(get_db)
):
    """
    Update an existing goal.
    
    Allows modification of goal attributes while preserving
    AI analysis and task relationships.
    """
    try:
        # Get existing goal
        query = select(Goal).where(Goal.id == goal_id)
        result = await db.execute(query)
        goal = result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        # Update goal attributes
        update_data = goal_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(goal, field, value)
        
        await db.commit()
        await db.refresh(goal)
        
        logger.info("Goal updated", goal_id=str(goal.id))
        
        return GoalResponse(
            id=goal.id,
            title=goal.title,
            description=goal.description,
            target_date=goal.target_date,
            complexity_level=goal.complexity_level,
            status=goal.status,
            progress_percentage=goal.progress_percentage,
            created_at=goal.created_at,
            updated_at=goal.updated_at
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to update goal", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to update goal")


@router.delete("/{goal_id}", status_code=204)
async def delete_goal(
    goal_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """
    Delete a goal and all associated tasks.
    
    This is a destructive operation that removes the goal
    and all its tasks and dependencies.
    """
    try:
        # Get goal
        query = select(Goal).where(Goal.id == goal_id)
        result = await db.execute(query)
        goal = result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        # Delete goal (cascades to tasks and dependencies)
        await db.delete(goal)
        await db.commit()
        
        logger.info("Goal deleted", goal_id=str(goal_id))
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to delete goal", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to delete goal")


@router.get("/{goal_id}/stats")
async def get_goal_stats(
    goal_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """
    Get comprehensive statistics for a goal.
    
    Returns task counts, progress metrics, time estimates,
    and other analytical data.
    """
    try:
        # Verify goal exists
        goal_query = select(Goal).where(Goal.id == goal_id)
        goal_result = await db.execute(goal_query)
        goal = goal_result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        # Get task statistics
        stats_query = select(
            func.count(Task.id).label("total_tasks"),
            func.sum(Task.estimated_hours).label("total_estimated_hours"),
            func.sum(Task.actual_hours).label("total_actual_hours"),
            func.count(Task.id).filter(Task.status == "completed").label("completed_tasks"),
            func.count(Task.id).filter(Task.status == "in_progress").label("in_progress_tasks"),
            func.count(Task.id).filter(Task.status == "blocked").label("blocked_tasks"),
        ).where(Task.goal_id == goal_id)
        
        stats_result = await db.execute(stats_query)
        stats = stats_result.first()
        
        return {
            "goal_id": str(goal_id),
            "total_tasks": stats.total_tasks or 0,
            "completed_tasks": stats.completed_tasks or 0,
            "in_progress_tasks": stats.in_progress_tasks or 0,
            "blocked_tasks": stats.blocked_tasks or 0,
            "completion_rate": (stats.completed_tasks / stats.total_tasks * 100) if stats.total_tasks else 0,
            "total_estimated_hours": float(stats.total_estimated_hours or 0),
            "total_actual_hours": float(stats.total_actual_hours or 0),
            "efficiency_ratio": (stats.total_actual_hours / stats.total_estimated_hours) if stats.total_estimated_hours else None,
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to get goal stats", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to retrieve goal statistics")


async def process_goal_with_ai(goal_id: UUID, db_url: str):
    """
    Background task to process goal with AI analysis and task generation.
    
    This function runs asynchronously to avoid blocking the API response.
    """
    from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
    
    engine = create_async_engine(db_url)
    SessionLocal = async_sessionmaker(engine, expire_on_commit=False)
    
    try:
        async with SessionLocal() as db:
            # Get goal
            query = select(Goal).where(Goal.id == goal_id)
            result = await db.execute(query)
            goal = result.scalar_one_or_none()
            
            if not goal:
                logger.error("Goal not found for AI processing", goal_id=str(goal_id))
                return
            
            # Run AI analysis
            analysis = await ai_service.analyze_goal(goal)
            
            # Generate tasks
            task_data_list = await ai_service.generate_tasks(goal, analysis)
            
            # Create tasks in database
            tasks = []
            for task_data in task_data_list:
                task = Task(
                    goal_id=goal.id,
                    title=task_data["title"],
                    description=task_data["description"],
                    estimated_hours=task_data["estimated_hours"],
                    priority=task_data["priority"],
                    ai_generated=True,
                    ai_confidence=task_data.get("ai_confidence", 85)
                )
                tasks.append(task)
                db.add(task)
            
            # Update goal with AI analysis
            goal.ai_analysis = analysis
            goal.status = GoalStatus.ACTIVE
            
            await db.commit()
            
            # Generate dependencies
            if len(tasks) > 1:
                dependencies = await ai_service.generate_dependencies(task_data_list)
                # TODO: Create dependency objects in database
            
            logger.info("AI processing completed", 
                       goal_id=str(goal_id), 
                       task_count=len(tasks))
            
    except Exception as e:
        logger.error("AI processing failed", goal_id=str(goal_id), error=str(e))
    finally:
        await engine.dispose()