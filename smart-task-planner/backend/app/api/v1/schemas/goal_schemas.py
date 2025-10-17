"""
Goal API Schemas

Pydantic models for goal-related API request and response validation.
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from uuid import UUID

from app.models import GoalStatus


class GoalCreate(BaseModel):
    """Schema for creating a new goal."""
    
    title: str = Field(
        ..., 
        min_length=5, 
        max_length=255,
        description="Clear, specific goal title",
        examples=["Launch mobile app in 3 months", "Complete machine learning course"]
    )
    description: Optional[str] = Field(
        None, 
        max_length=2000,
        description="Detailed goal description with context and requirements"
    )
    target_date: Optional[datetime] = Field(
        None,
        description="Target completion date for the goal"
    )
    complexity_level: int = Field(
        5,
        ge=1,
        le=10,
        description="Goal complexity on a scale of 1-10 (1=simple, 10=very complex)"
    )


class GoalUpdate(BaseModel):
    """Schema for updating an existing goal."""
    
    title: Optional[str] = Field(None, min_length=5, max_length=255)
    description: Optional[str] = Field(None, max_length=2000)
    target_date: Optional[datetime] = None
    complexity_level: Optional[int] = Field(None, ge=1, le=10)
    status: Optional[GoalStatus] = None
    progress_percentage: Optional[int] = Field(None, ge=0, le=100)


class GoalResponse(BaseModel):
    """Schema for goal list responses."""
    
    id: UUID
    title: str
    description: Optional[str]
    target_date: Optional[datetime]
    complexity_level: int
    status: GoalStatus
    progress_percentage: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class TaskSummary(BaseModel):
    """Summary schema for tasks within goal responses."""
    
    id: UUID
    title: str
    status: str
    priority: str
    estimated_hours: Optional[float]
    completion_percentage: int


class GoalDetailResponse(GoalResponse):
    """Schema for detailed goal responses including tasks and AI analysis."""
    
    ai_analysis: Optional[Dict[str, Any]] = Field(
        None,
        description="AI-generated analysis and insights about the goal"
    )
    tasks: List[Dict[str, Any]] = Field(
        default_factory=list,
        description="List of tasks associated with this goal"
    )
    
    # Computed properties
    total_estimated_hours: Optional[float] = Field(
        None,
        description="Sum of estimated hours for all tasks"
    )
    completed_tasks: Optional[int] = Field(
        None,
        description="Number of completed tasks"
    )
    total_tasks: Optional[int] = Field(
        None,
        description="Total number of tasks"
    )


class GoalAnalysisRequest(BaseModel):
    """Schema for requesting AI analysis of a goal."""
    
    goal_id: UUID
    regenerate: bool = Field(
        False,
        description="Whether to regenerate analysis even if it already exists"
    )


class GoalOptimizationRequest(BaseModel):
    """Schema for requesting timeline optimization."""
    
    goal_id: UUID
    constraints: Optional[Dict[str, Any]] = Field(
        None,
        description="Additional constraints for optimization (resources, deadlines, etc.)"
    )


class GoalExportRequest(BaseModel):
    """Schema for exporting goal data."""
    
    goal_id: UUID
    format: str = Field(
        "pdf",
        regex="^(pdf|csv|json|xlsx)$",
        description="Export format (pdf, csv, json, xlsx)"
    )
    include_tasks: bool = Field(
        True,
        description="Whether to include task details in export"
    )
    include_analysis: bool = Field(
        True,
        description="Whether to include AI analysis in export"
    )