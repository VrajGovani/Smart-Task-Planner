"""
AI Services API Schemas

Pydantic models for AI-related API request and response validation.
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from uuid import UUID


class AnalysisRequest(BaseModel):
    """Schema for requesting AI goal analysis."""
    
    goal_id: UUID = Field(..., description="ID of the goal to analyze")
    regenerate: bool = Field(False, description="Force regeneration of analysis")


class AnalysisResponse(BaseModel):
    """Schema for AI analysis response."""
    
    goal_id: UUID
    analysis: Dict[str, Any] = Field(..., description="Comprehensive AI analysis results")
    status: str = Field(..., description="Analysis status (completed, existing, failed)")


class OptimizationRequest(BaseModel):
    """Schema for requesting timeline optimization."""
    
    goal_id: UUID = Field(..., description="ID of the goal to optimize")
    constraints: Optional[Dict[str, Any]] = Field(None, description="Additional optimization constraints")


class OptimizationResponse(BaseModel):
    """Schema for optimization response."""
    
    goal_id: UUID
    optimization: Dict[str, Any] = Field(..., description="Timeline optimization recommendations")
    task_count: int = Field(..., description="Number of tasks analyzed")


class TaskGenerationRequest(BaseModel):
    """Schema for AI task generation."""
    
    goal_id: UUID = Field(..., description="ID of the goal to generate tasks for")
    regenerate: bool = Field(False, description="Regenerate tasks even if they exist")
    max_tasks: Optional[int] = Field(None, ge=5, le=20, description="Maximum number of tasks to generate")


class InsightsResponse(BaseModel):
    """Schema for AI insights response."""
    
    goal_id: UUID
    insights: Dict[str, Any] = Field(..., description="AI-generated insights and recommendations")
    generated_at: str = Field(..., description="Timestamp when insights were generated")