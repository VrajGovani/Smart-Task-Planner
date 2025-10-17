"""
Task Dependency Database Model

Represents relationships between tasks, including prerequisites
and dependencies for proper project scheduling.
"""

from sqlalchemy import Column, Integer, Enum, Boolean, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum

from app.core.database import Base


class DependencyType(str, enum.Enum):
    """Task dependency type enumeration."""
    FINISH_TO_START = "finish_to_start"  # Most common: Task B starts after Task A finishes
    START_TO_START = "start_to_start"    # Task B starts when Task A starts
    FINISH_TO_FINISH = "finish_to_finish"  # Task B finishes when Task A finishes
    START_TO_FINISH = "start_to_finish"  # Task B finishes when Task A starts (rare)


class TaskDependency(Base):
    """
    Task dependency model representing relationships between tasks.
    
    Defines how tasks are connected and the order in which they
    should be executed for optimal project completion.
    """
    
    __tablename__ = "task_dependencies"
    
    # Primary key
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    
    # Foreign keys to tasks
    predecessor_id = Column(UUID(as_uuid=True), ForeignKey("tasks.id"), nullable=False, index=True)
    successor_id = Column(UUID(as_uuid=True), ForeignKey("tasks.id"), nullable=False, index=True)
    
    # Dependency characteristics
    dependency_type = Column(
        Enum(DependencyType), 
        default=DependencyType.FINISH_TO_START, 
        nullable=False
    )
    
    # Lag time (in days) - can be negative for lead time
    lag_days = Column(Integer, default=0, nullable=False)
    
    # Critical path indicator
    is_critical = Column(Boolean, default=False, nullable=False)
    
    # AI-generated dependency
    ai_generated = Column(Boolean, default=False, nullable=False)
    ai_confidence = Column(Integer, nullable=True)  # 1-100 confidence score
    
    # Relationships
    predecessor_task = relationship(
        "Task",
        foreign_keys=[predecessor_id],
        back_populates="successors"
    )
    
    successor_task = relationship(
        "Task",
        foreign_keys=[successor_id],
        back_populates="predecessors"
    )
    
    # Constraints
    __table_args__ = (
        UniqueConstraint('predecessor_id', 'successor_id', name='uq_task_dependency'),
    )
    
    def __repr__(self) -> str:
        return (
            f"<TaskDependency(predecessor={self.predecessor_id}, "
            f"successor={self.successor_id}, type='{self.dependency_type}')>"
        )
    
    @property
    def is_finish_to_start(self) -> bool:
        """Check if this is a finish-to-start dependency."""
        return self.dependency_type == DependencyType.FINISH_TO_START
    
    def to_dict(self) -> dict:
        """Convert dependency to dictionary representation."""
        return {
            "id": str(self.id),
            "predecessor_id": str(self.predecessor_id),
            "successor_id": str(self.successor_id),
            "dependency_type": self.dependency_type.value,
            "lag_days": self.lag_days,
            "is_critical": self.is_critical,
            "ai_generated": self.ai_generated,
            "ai_confidence": self.ai_confidence,
        }