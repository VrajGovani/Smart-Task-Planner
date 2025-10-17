"""
Model package initialization.

Imports all database models to ensure they're registered with SQLAlchemy.
"""

from app.models.goal import Goal, GoalStatus
from app.models.task import Task, TaskStatus, Priority
from app.models.dependency import TaskDependency, DependencyType

__all__ = [
    "Goal",
    "GoalStatus", 
    "Task",
    "TaskStatus",
    "Priority",
    "TaskDependency",
    "DependencyType",
]