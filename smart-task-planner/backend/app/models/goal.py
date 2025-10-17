"""
Goal Database Model

Represents a user's goal or objective that needs to be broken down
into actionable tasks with timelines.
"""

from sqlalchemy import Column, String, Text, DateTime, Integer, Enum, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum

from app.core.database import Base


class GoalStatus(str, enum.Enum):
    """Goal status enumeration."""
    DRAFT = "draft"
    ACTIVE = "active"
    ON_HOLD = "on_hold"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Goal(Base):
    """
    Goal model representing a high-level objective.
    
    A goal is broken down into multiple tasks by the AI system.
    Each goal has a timeline, complexity level, and current status.
    """
    
    __tablename__ = "goals"
    
    # Primary key
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    
    # Basic information
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    
    # Timeline
    target_date = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), default=func.now(), onupdate=func.now(), nullable=False)
    
    # Goal characteristics
    complexity_level = Column(Integer, nullable=False, default=5)  # 1-10 scale
    status = Column(Enum(GoalStatus), default=GoalStatus.DRAFT, nullable=False, index=True)
    
    # AI Analysis Results
    ai_analysis = Column(JSON, nullable=True)  # Stores AI-generated insights
    
    # Progress tracking
    progress_percentage = Column(Integer, default=0, nullable=False)
    
    # Relationships
    tasks = relationship("Task", back_populates="goal", cascade="all, delete-orphan")
    
    def __repr__(self) -> str:
        return f"<Goal(id={self.id}, title='{self.title}', status='{self.status}')>"
    
    @property
    def is_active(self) -> bool:
        """Check if goal is currently active."""
        return self.status == GoalStatus.ACTIVE
    
    @property
    def is_completed(self) -> bool:
        """Check if goal is completed."""
        return self.status == GoalStatus.COMPLETED
    
    def to_dict(self) -> dict:
        """Convert goal to dictionary representation."""
        return {
            "id": str(self.id),
            "title": self.title,
            "description": self.description,
            "target_date": self.target_date.isoformat() if self.target_date else None,
            "complexity_level": self.complexity_level,
            "status": self.status.value,
            "progress_percentage": self.progress_percentage,
            "ai_analysis": self.ai_analysis,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }