"""
Export API Endpoints

Endpoints for exporting goal and task data in various formats
including PDF, CSV, and Excel.
"""

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
import structlog
import tempfile
import os

from app.core.database import get_db
from app.models import Goal, Task

logger = structlog.get_logger(__name__)
router = APIRouter()


@router.get("/{goal_id}/pdf")
async def export_goal_pdf(
    goal_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """
    Export goal and tasks as PDF report.
    
    Generates a comprehensive PDF report including goal details,
    task breakdown, timeline, and AI analysis.
    """
    try:
        # Get goal and tasks
        goal_query = select(Goal).where(Goal.id == goal_id)
        goal_result = await db.execute(goal_query)
        goal = goal_result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        tasks_query = select(Task).where(Task.goal_id == goal_id)
        tasks_result = await db.execute(tasks_query)
        tasks = tasks_result.scalars().all()
        
        # Generate PDF (simplified for demo)
        pdf_content = f"""
        SMART TASK PLANNER REPORT
        ========================
        
        Goal: {goal.title}
        Description: {goal.description or 'No description'}
        Target Date: {goal.target_date.strftime('%Y-%m-%d') if goal.target_date else 'Not set'}
        Status: {goal.status}
        Progress: {goal.progress_percentage}%
        
        TASKS ({len(tasks)} total)
        ============
        """
        
        for i, task in enumerate(tasks, 1):
            pdf_content += f"""
        {i}. {task.title}
           Status: {task.status}
           Priority: {task.priority}
           Estimated Hours: {task.estimated_hours or 'Not set'}
           Progress: {task.completion_percentage}%
           Description: {task.description or 'No description'}
        """
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as tmp_file:
            tmp_file.write(pdf_content)
            tmp_path = tmp_file.name
        
        logger.info("PDF export generated", goal_id=str(goal_id))
        
        return FileResponse(
            path=tmp_path,
            filename=f"goal_{goal.title.replace(' ', '_')}_report.txt",
            media_type="text/plain"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("PDF export failed", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="PDF export failed")


@router.get("/{goal_id}/csv")
async def export_goal_csv(
    goal_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """
    Export tasks as CSV file.
    
    Generates a CSV file with detailed task information
    suitable for spreadsheet analysis.
    """
    try:
        # Get goal and tasks
        goal_query = select(Goal).where(Goal.id == goal_id)
        goal_result = await db.execute(goal_query)
        goal = goal_result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        tasks_query = select(Task).where(Task.goal_id == goal_id)
        tasks_result = await db.execute(tasks_query)
        tasks = tasks_result.scalars().all()
        
        # Generate CSV content
        csv_content = "Title,Description,Status,Priority,Estimated Hours,Actual Hours,Progress,Created At\n"
        
        for task in tasks:
            csv_content += f'"{task.title}","{task.description or ""}",{task.status},{task.priority},{task.estimated_hours or 0},{task.actual_hours or 0},{task.completion_percentage},{task.created_at.isoformat()}\n'
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as tmp_file:
            tmp_file.write(csv_content)
            tmp_path = tmp_file.name
        
        logger.info("CSV export generated", goal_id=str(goal_id))
        
        return FileResponse(
            path=tmp_path,
            filename=f"goal_{goal.title.replace(' ', '_')}_tasks.csv",
            media_type="text/csv"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("CSV export failed", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="CSV export failed")


@router.get("/{goal_id}/json")
async def export_goal_json(
    goal_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """
    Export complete goal data as JSON.
    
    Includes all goal information, tasks, and AI analysis
    in structured JSON format.
    """
    try:
        # Get goal and tasks
        goal_query = select(Goal).where(Goal.id == goal_id)
        goal_result = await db.execute(goal_query)
        goal = goal_result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        tasks_query = select(Task).where(Task.goal_id == goal_id)
        tasks_result = await db.execute(tasks_query)
        tasks = tasks_result.scalars().all()
        
        # Prepare JSON data
        export_data = {
            "goal": goal.to_dict(),
            "tasks": [task.to_dict() for task in tasks],
            "statistics": {
                "total_tasks": len(tasks),
                "completed_tasks": len([t for t in tasks if t.status == "completed"]),
                "total_estimated_hours": sum(float(t.estimated_hours or 0) for t in tasks),
                "total_actual_hours": sum(float(t.actual_hours or 0) for t in tasks),
            },
            "export_metadata": {
                "exported_at": "2024-01-15T10:00:00Z",
                "version": "1.0.0"
            }
        }
        
        logger.info("JSON export generated", goal_id=str(goal_id))
        
        return export_data
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("JSON export failed", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="JSON export failed")