"""
Tasks API Endpoints

RESTful API endpoints for task management including
progress tracking and dependency management.
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from uuid import UUID
import structlog

from app.core.database import get_db
from app.models import Task, TaskStatus, Priority
from app.api.v1.schemas.task_schemas import (
    TaskCreate, TaskUpdate, TaskResponse, TaskDetailResponse
)

logger = structlog.get_logger(__name__)
router = APIRouter()


@router.get("/", response_model=List[TaskResponse])
async def list_tasks(
    skip: int = 0,
    limit: int = 100,
    status: Optional[TaskStatus] = None,
    priority: Optional[Priority] = None,
    goal_id: Optional[UUID] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    List tasks with optional filtering.
    
    Supports filtering by status, priority, and goal association.
    """
    try:
        query = select(Task)
        
        if status:
            query = query.where(Task.status == status)
        if priority:
            query = query.where(Task.priority == priority)
        if goal_id:
            query = query.where(Task.goal_id == goal_id)
        
        query = query.offset(skip).limit(limit).order_by(Task.created_at.desc())
        
        result = await db.execute(query)
        tasks = result.scalars().all()
        
        return [TaskResponse.from_orm(task) for task in tasks]
        
    except Exception as e:
        logger.error("Failed to list tasks", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to retrieve tasks")


@router.get("/{task_id}", response_model=TaskDetailResponse)
async def get_task(
    task_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """
    Get detailed information about a specific task.
    """
    try:
        query = select(Task).where(Task.id == task_id)
        result = await db.execute(query)
        task = result.scalar_one_or_none()
        
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        
        return TaskDetailResponse.from_orm(task)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to get task", task_id=str(task_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to retrieve task")


@router.post("/", response_model=TaskResponse, status_code=201)
async def create_task(
    task_data: TaskCreate,
    db: AsyncSession = Depends(get_db)
):
    """
    Create a new task manually.
    """
    try:
        task = Task(**task_data.dict())
        
        db.add(task)
        await db.commit()  
        await db.refresh(task)
        
        logger.info("Task created", task_id=str(task.id), title=task.title)
        
        return TaskResponse.from_orm(task)
        
    except Exception as e:
        logger.error("Failed to create task", error=str(e))
        raise HTTPException(status_code=500, detail="Failed to create task")


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: UUID,
    task_update: TaskUpdate,
    db: AsyncSession = Depends(get_db)
):
    """
    Update an existing task.
    """
    try:
        # Get existing task
        query = select(Task).where(Task.id == task_id)
        result = await db.execute(query)
        task = result.scalar_one_or_none()
        
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        
        # Update task attributes
        update_data = task_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(task, field, value)
        
        await db.commit()
        await db.refresh(task)
        
        logger.info("Task updated", task_id=str(task.id))
        
        return TaskResponse.from_orm(task)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to update task", task_id=str(task_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to update task")


@router.delete("/{task_id}", status_code=204)
async def delete_task(
    task_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """
    Delete a task.
    """
    try:
        query = select(Task).where(Task.id == task_id)
        result = await db.execute(query)
        task = result.scalar_one_or_none()
        
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        
        await db.delete(task)
        await db.commit()
        
        logger.info("Task deleted", task_id=str(task_id))
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to delete task", task_id=str(task_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to delete task")


@router.patch("/{task_id}/progress")
async def update_task_progress(
    task_id: UUID,
    progress: int,
    db: AsyncSession = Depends(get_db)
):
    """
    Update task progress percentage.
    """
    try:
        if not 0 <= progress <= 100:
            raise HTTPException(status_code=400, detail="Progress must be between 0 and 100")
        
        # Update task progress
        query = update(Task).where(Task.id == task_id).values(
            completion_percentage=progress,
            status=TaskStatus.COMPLETED if progress == 100 else TaskStatus.IN_PROGRESS
        )
        
        result = await db.execute(query)
        
        if result.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")
        
        await db.commit()
        
        logger.info("Task progress updated", task_id=str(task_id), progress=progress)
        
        return {"message": "Progress updated successfully", "progress": progress}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to update task progress", task_id=str(task_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to update task progress")