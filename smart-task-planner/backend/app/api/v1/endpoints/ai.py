"""
AI Services API Endpoints

Specialized endpoints for AI-powered features including
goal analysis, task generation, and optimization.
"""

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
import structlog

from app.core.database import get_db
from app.models import Goal, Task
from app.services.ai_service import ai_service
from app.api.v1.schemas.ai_schemas import (
    AnalysisRequest, OptimizationRequest, 
    AnalysisResponse, OptimizationResponse
)

logger = structlog.get_logger(__name__)
router = APIRouter()


@router.post("/analyze-goal", response_model=AnalysisResponse)
async def analyze_goal(
    request: AnalysisRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    """
    Perform world-class comprehensive AI analysis of a goal.
    
    Features advanced AI capabilities including:
    - Multi-model consensus for critical decisions
    - Comprehensive feasibility assessment
    - Advanced risk analysis and mitigation strategies  
    - Strategic alignment and business impact analysis
    - Resource optimization and timeline predictions
    - Industry benchmarking and best practices
    """
    try:
        # Get goal
        query = select(Goal).where(Goal.id == request.goal_id)
        result = await db.execute(query)
        goal = result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        # Check if analysis already exists and regeneration not requested
        if goal.ai_analysis and not request.regenerate:
            return AnalysisResponse(
                goal_id=goal.id,
                analysis=goal.ai_analysis,
                status="existing"
            )
        
        # Perform AI analysis
        analysis = await ai_service.analyze_goal(goal)
        
        # Update goal with analysis
        goal.ai_analysis = analysis
        await db.commit()
        
        logger.info("Goal analysis completed", goal_id=str(goal.id))
        
        return AnalysisResponse(
            goal_id=goal.id,
            analysis=analysis,
            status="completed"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("AI analysis failed", goal_id=str(request.goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="AI analysis failed")


@router.post("/generate-tasks/{goal_id}")
async def generate_tasks(
    goal_id: UUID,
    regenerate: bool = False,
    db: AsyncSession = Depends(get_db)
):
    """
    Generate AI-powered task breakdown for a goal.
    
    Creates intelligent task decomposition with time estimates,
    priorities, and dependency suggestions.
    """
    try:
        # Get goal
        query = select(Goal).where(Goal.id == goal_id)
        result = await db.execute(query)
        goal = result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        # Check if tasks already exist
        existing_tasks_query = select(Task).where(Task.goal_id == goal_id)
        existing_tasks_result = await db.execute(existing_tasks_query)
        existing_tasks = existing_tasks_result.scalars().all()
        
        if existing_tasks and not regenerate:
            return {
                "message": "Tasks already exist. Use regenerate=true to recreate them.",
                "existing_task_count": len(existing_tasks)
            }
        
        # Delete existing AI-generated tasks if regenerating
        if regenerate and existing_tasks:
            for task in existing_tasks:
                if task.ai_generated:
                    await db.delete(task)
            await db.commit()
        
        # Ensure we have AI analysis
        if not goal.ai_analysis:
            analysis = await ai_service.analyze_goal(goal)
            goal.ai_analysis = analysis
            await db.commit()
        else:
            analysis = goal.ai_analysis
        
        # Generate tasks
        task_data_list = await ai_service.generate_tasks(goal, analysis)
        
        # Create tasks in database
        created_tasks = []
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
            created_tasks.append(task)
            db.add(task)
        
        await db.commit()
        
        logger.info("AI tasks generated", 
                   goal_id=str(goal_id), 
                   task_count=len(created_tasks))
        
        return {
            "message": "Tasks generated successfully",
            "task_count": len(created_tasks),
            "tasks": [task.to_dict() for task in created_tasks]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Task generation failed", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="Task generation failed")


@router.post("/optimize-timeline", response_model=OptimizationResponse)
async def optimize_timeline(
    request: OptimizationRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    AI-powered timeline optimization.
    
    Analyzes current project timeline and provides recommendations
    for schedule compression, resource optimization, and risk mitigation.
    """
    try:
        # Get goal and tasks
        goal_query = select(Goal).where(Goal.id == request.goal_id)
        goal_result = await db.execute(goal_query)
        goal = goal_result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        tasks_query = select(Task).where(Task.goal_id == request.goal_id)
        tasks_result = await db.execute(tasks_query)
        tasks = tasks_result.scalars().all()
        
        if not tasks:
            raise HTTPException(status_code=400, detail="No tasks found for optimization")
        
        # Perform optimization
        optimization = await ai_service.optimize_timeline(goal, tasks)
        
        logger.info("Timeline optimization completed", goal_id=str(goal.id))
        
        return OptimizationResponse(
            goal_id=goal.id,
            optimization=optimization,
            task_count=len(tasks)
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Timeline optimization failed", 
                    goal_id=str(request.goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="Timeline optimization failed")


@router.get("/insights/{goal_id}")
async def get_ai_insights(
    goal_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """
    Get AI-generated insights and recommendations for a goal.
    
    Provides strategic insights, risk analysis, and optimization
    suggestions based on current goal and task status.
    """
    try:
        # Get goal with tasks
        goal_query = select(Goal).where(Goal.id == goal_id)
        goal_result = await db.execute(goal_query)
        goal = goal_result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        tasks_query = select(Task).where(Task.goal_id == goal_id)
        tasks_result = await db.execute(tasks_query)
        tasks = tasks_result.scalars().all()
        
        # Prepare insights
        insights = {
            "goal_analysis": goal.ai_analysis,
            "progress_insights": {
                "total_tasks": len(tasks),
                "completed_tasks": len([t for t in tasks if t.status == "completed"]),
                "in_progress_tasks": len([t for t in tasks if t.status == "in_progress"]),
                "blocked_tasks": len([t for t in tasks if t.status == "blocked"]),
            },
            "recommendations": [],
            "risks": [],
            "next_actions": []
        }
        
        # Add dynamic recommendations based on current state
        completed_ratio = insights["progress_insights"]["completed_tasks"] / len(tasks) if tasks else 0
        
        if completed_ratio < 0.1:
            insights["recommendations"].append({
                "type": "getting_started",
                "message": "Consider starting with high-priority tasks to build momentum",
                "priority": "high"
            })
        elif completed_ratio > 0.8:
            insights["recommendations"].append({
                "type": "final_push",
                "message": "You're in the final stretch! Focus on completing remaining tasks",
                "priority": "medium"
            })
        
        if insights["progress_insights"]["blocked_tasks"] > 0:
            insights["risks"].append({
                "type": "blocked_tasks",
                "message": f"{insights['progress_insights']['blocked_tasks']} tasks are blocked",
                "impact": "high"
            })
        
        return insights
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to get AI insights", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to retrieve AI insights")


@router.post("/analyze-goal-comprehensive/{goal_id}")
async def analyze_goal_comprehensive(
    goal_id: UUID,
    analysis_depth: str = "standard",
    regenerate: bool = False,
    db: AsyncSession = Depends(get_db)
):
    """
    Perform world-class comprehensive goal analysis using advanced AI.
    
    Analysis depths:
    - quick: Fast basic analysis
    - standard: Comprehensive analysis (default)  
    - deep: Exhaustive analysis with benchmarking
    - strategic: Executive-level strategic analysis with ROI
    
    Features:
    - Multi-model AI consensus
    - Feasibility assessment with confidence intervals
    - Resource requirement analysis
    - Timeline optimization with uncertainty modeling
    - Comprehensive risk assessment
    - Strategic alignment analysis
    - Industry benchmarking
    """
    try:
        # Get goal and existing tasks
        goal_query = select(Goal).where(Goal.id == goal_id)
        goal_result = await db.execute(goal_query)
        goal = goal_result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        # Get existing tasks
        tasks_query = select(Task).where(Task.goal_id == goal_id)
        tasks_result = await db.execute(tasks_query)
        existing_tasks = tasks_result.scalars().all()
        
        # Check cache unless regeneration requested
        if goal.ai_analysis and not regenerate and analysis_depth == "standard":
            logger.info("Returning cached comprehensive analysis", goal_id=str(goal_id))
            return {
                "goal_id": goal_id,
                "analysis": goal.ai_analysis,
                "cached": True,
                "analysis_depth": analysis_depth
            }
        
        # Perform comprehensive analysis
        logger.info("Starting comprehensive goal analysis", 
                   goal_id=str(goal_id), depth=analysis_depth, task_count=len(existing_tasks))
        
        analysis = await ai_service.analyze_goal_comprehensive(
            goal=goal,
            existing_tasks=list(existing_tasks),
            analysis_depth=analysis_depth,
            context={"endpoint": "comprehensive_analysis"}
        )
        
        # Update goal with analysis if standard depth
        if analysis_depth == "standard":
            goal.ai_analysis = analysis["goal_analysis"]
            await db.commit()
        
        logger.info("Comprehensive goal analysis completed", goal_id=str(goal_id))
        
        return {
            "goal_id": goal_id,
            "analysis": analysis,
            "cached": False,
            "analysis_depth": analysis_depth,
            "status": "completed"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Comprehensive goal analysis failed", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="Comprehensive analysis failed")


@router.post("/optimize-timeline-advanced/{goal_id}")
async def optimize_timeline_advanced(
    goal_id: UUID,
    objectives: list[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    Advanced timeline optimization using multiple algorithms.
    
    Algorithms used:
    - Critical Path Method (CPM)
    - Resource leveling and smoothing
    - Monte Carlo simulation for uncertainty
    - Multi-objective genetic algorithm optimization
    
    Objectives (optional):
    - minimize_duration: Focus on shortest timeline
    - minimize_cost: Optimize for cost efficiency
    - maximize_quality: Prioritize quality outcomes
    - balance_resources: Smooth resource utilization
    - minimize_risk: Conservative optimization
    """
    try:
        # Get goal, tasks, and dependencies
        goal_query = select(Goal).where(Goal.id == goal_id)
        goal_result = await db.execute(goal_query)
        goal = goal_result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        # Get tasks and dependencies
        tasks_query = select(Task).where(Task.goal_id == goal_id)
        tasks_result = await db.execute(tasks_query)
        tasks = list(tasks_result.scalars().all())
        
        # Get task dependencies (this would need a proper query based on your schema)
        dependencies = []  # Placeholder - implement based on your dependency model
        
        if not tasks:
            raise HTTPException(status_code=400, detail="No tasks found for optimization")
        
        logger.info("Starting advanced timeline optimization", 
                   goal_id=str(goal_id), task_count=len(tasks), objectives=objectives)
        
        # Perform advanced optimization
        optimization_result = await ai_service.optimize_timeline_comprehensive(
            tasks=tasks,
            dependencies=dependencies,
            objectives=objectives or ["minimize_duration", "balance_resources"],
            constraints={"max_team_size": 10, "budget_limit": None}
        )
        
        logger.info("Advanced timeline optimization completed", goal_id=str(goal_id))
        
        return {
            "goal_id": goal_id,
            "optimization": optimization_result,
            "status": "completed",
            "objectives_used": objectives or ["minimize_duration", "balance_resources"]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Advanced timeline optimization failed", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="Timeline optimization failed")


@router.get("/progress-insights-advanced/{goal_id}")
async def get_advanced_progress_insights(
    goal_id: UUID,
    include_predictions: bool = True,
    db: AsyncSession = Depends(get_db)
):
    """
    Get advanced AI-powered progress insights and predictions.
    
    Features:
    - Multi-model analysis of progress patterns
    - Predictive analytics for completion timelines
    - Risk assessment and early warning systems
    - Resource utilization analysis
    - Quality trend analysis
    - Actionable recommendations with confidence scores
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
        tasks = list(tasks_result.scalars().all())
        
        if not tasks:
            return {
                "goal_id": goal_id,
                "message": "No tasks found - cannot provide progress insights",
                "insights": {"progress_metrics": {"completion_percentage": 0}}
            }
        
        logger.info("Generating advanced progress insights", 
                   goal_id=str(goal_id), task_count=len(tasks))
        
        # Generate advanced insights
        insights = await ai_service.generate_progress_insights(
            goal=goal,
            tasks=tasks,
            completion_data={"include_predictions": include_predictions}
        )
        
        logger.info("Advanced progress insights generated", goal_id=str(goal_id))
        
        return {
            "goal_id": goal_id,
            "insights": insights,
            "generated_at": insights.get("analysis_timestamp"),
            "confidence": insights.get("confidence", 75)
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to generate advanced progress insights", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="Failed to generate advanced insights")


@router.post("/risk-assessment-comprehensive/{goal_id}")
async def get_comprehensive_risk_assessment(
    goal_id: UUID,
    include_mitigation: bool = True,
    db: AsyncSession = Depends(get_db)
):
    """
    Generate comprehensive risk assessment using advanced AI analysis.
    
    Features:
    - Multi-dimensional risk analysis (technical, resource, timeline, scope)
    - Probability and impact modeling
    - Risk interdependency analysis
    - Automated mitigation strategy generation
    - Contingency planning recommendations
    - Early warning indicators
    """
    try:
        # Get goal, tasks, and dependencies
        goal_query = select(Goal).where(Goal.id == goal_id)
        goal_result = await db.execute(goal_query)
        goal = goal_result.scalar_one_or_none()
        
        if not goal:
            raise HTTPException(status_code=404, detail="Goal not found")
        
        tasks_query = select(Task).where(Task.goal_id == goal_id)
        tasks_result = await db.execute(tasks_query)
        tasks = list(tasks_result.scalars().all())
        
        # Get dependencies (implement based on your schema)
        dependencies = []  # Placeholder
        
        logger.info("Generating comprehensive risk assessment", 
                   goal_id=str(goal_id), task_count=len(tasks))
        
        # Perform risk assessment
        risk_assessment = await ai_service.generate_risk_assessment(
            goal=goal,
            tasks=tasks,
            dependencies=dependencies,
            context={"include_mitigation": include_mitigation}
        )
        
        logger.info("Comprehensive risk assessment completed", goal_id=str(goal_id))
        
        return {
            "goal_id": goal_id,
            "risk_assessment": risk_assessment,
            "include_mitigation": include_mitigation,
            "status": "completed"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Comprehensive risk assessment failed", goal_id=str(goal_id), error=str(e))
        raise HTTPException(status_code=500, detail="Risk assessment failed")


@router.get("/ai-analytics")
async def get_ai_service_analytics():
    """
    Get AI service performance analytics and health metrics.
    
    Provides insights into:
    - Service performance and response times
    - Success rates and error patterns  
    - Model performance comparisons
    - Advanced feature utilization
    - System health indicators
    """
    try:
        analytics = ai_service.get_analytics()
        
        return {
            "analytics": analytics,
            "service_status": "healthy" if analytics["success_rate"] > 0.8 else "degraded",
            "advanced_features_enabled": analytics["advanced_mode_enabled"],
            "recommendations": [
                "All systems operating normally" if analytics["success_rate"] > 0.9 
                else "Monitor error rates - consider scaling resources"
            ]
        }
        
    except Exception as e:
        logger.error("Failed to get AI analytics", error=str(e))
        raise HTTPException(status_code=500, detail="Analytics unavailable")