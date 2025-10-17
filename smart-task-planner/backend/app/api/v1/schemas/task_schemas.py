"""
Task API Schemas

Pydantic models for task-related API request and response validation.
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID

from app.models import TaskStatus, Priority


class TaskCreate(BaseModel):
    """Schema for creating a new task."""
    
    goal_id: UUID = Field(..., description="ID of the goal this task belongs to")
    title: str = Field(..., min_length=3, max_length=255, description="Task title")
    description: Optional[str] = Field(None, max_length=1000, description="Task description")
    estimated_hours: Optional[float] = Field(None, ge=0, description="Estimated hours to complete")
    start_date: Optional[datetime] = Field(None, description="Planned start date")
    end_date: Optional[datetime] = Field(None, description="Planned end date")
    deadline: Optional[datetime] = Field(None, description="Task deadline")
    priority: Priority = Field(Priority.MEDIUM, description="Task priority level")


class TaskUpdate(BaseModel):
    """Schema for updating an existing task."""
    
    title: Optional[str] = Field(None, min_length=3, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    estimated_hours: Optional[float] = Field(None, ge=0)
    actual_hours: Optional[float] = Field(None, ge=0)
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    deadline: Optional[datetime] = None
    priority: Optional[Priority] = None
    status: Optional[TaskStatus] = None
    completion_percentage: Optional[int] = Field(None, ge=0, le=100)


class TaskResponse(BaseModel):
    """Schema for task responses."""
    
    id: UUID
    goal_id: UUID
    title: str
    description: Optional[str]
    estimated_hours: Optional[float]
    actual_hours: Optional[float]
    start_date: Optional[datetime]
    end_date: Optional[datetime]
    deadline: Optional[datetime]
    priority: Priority
    status: TaskStatus
    completion_percentage: int
    ai_generated: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class TaskDetailResponse(TaskResponse):
    """Schema for detailed task responses with additional metadata."""
    
    ai_confidence: Optional[float] = Field(None, description="AI confidence score (0-1)")
    
    # Computed fields
    is_overdue: Optional[bool] = Field(None, description="Whether task is past deadline")
    days_until_deadline: Optional[int] = Field(None, description="Days until deadline")
    estimated_completion_date: Optional[datetime] = Field(None, description="Estimated completion based on progress")