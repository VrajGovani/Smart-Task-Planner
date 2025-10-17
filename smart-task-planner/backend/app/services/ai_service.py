"""
AI Service for Intelligent Task Planning

Advanced LLM integration with world-class AI capabilities including:
- Multi-model consensus for critical decisions
- Advanced prompt engineering with domain expertise  
- Comprehensive goal analysis and feasibility assessment
- Sophisticated timeline optimization algorithms
- Risk assessment and mitigation strategies
- Performance analytics and recommendations
"""

import json
import asyncio
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime, timedelta
import structlog
from openai import AsyncOpenAI

from app.core.config import settings
from app.models import Goal, Task, TaskDependency, Priority, TaskStatus

# Import advanced AI components
try:
    from app.services.ai.prompt_engine import AdvancedPromptEngine, prompt_engine
    from app.services.ai.multi_model_service import MultiModelAIService, multi_model_service  
    from app.services.ai.timeline_optimizer import AdvancedTimelineOptimizer, timeline_optimizer
    from app.services.ai.goal_analyzer import AdvancedGoalAnalyzer, goal_analyzer, AnalysisDepth
    ADVANCED_AI_AVAILABLE = True
except ImportError as e:
    logger.warning("Advanced AI components not available", error=str(e))
    ADVANCED_AI_AVAILABLE = False

logger = structlog.get_logger(__name__)


class AITaskPlannerService:
    """
    World-class AI service for intelligent task planning and optimization.
    
    Features cutting-edge AI capabilities:
    - Multi-model consensus for critical decisions
    - Advanced prompt engineering with domain expertise
    - Comprehensive goal analysis and feasibility assessment  
    - Sophisticated timeline optimization algorithms
    - Risk assessment and mitigation strategies
    - Performance analytics and intelligent recommendations
    
    Uses GPT-4 Turbo with sophisticated prompt engineering to:
    - Analyze goals and extract context
    - Generate actionable task breakdowns
    - Identify task dependencies
    - Estimate timelines and priorities
    - Optimize project schedules
    """
    
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
        self.max_tokens = settings.OPENAI_MAX_TOKENS
        self.temperature = settings.OPENAI_TEMPERATURE
        
        # Initialize advanced AI components if available
        if ADVANCED_AI_AVAILABLE:
            self.prompt_engine = prompt_engine
            self.multi_model_service = multi_model_service
            self.timeline_optimizer = timeline_optimizer
            self.goal_analyzer = goal_analyzer
            self.advanced_mode = True
            logger.info("Initialized with advanced AI components")
        else:
            self.advanced_mode = False
            logger.warning("Running in basic mode - advanced AI components unavailable")
            
        # Performance and analytics tracking
        self.analytics = {
            "requests_processed": 0,
            "success_rate": 0.0,
            "average_response_time": 0.0,
            "model_performance": {},
            "error_count": 0,
            "cache_hits": 0
        }
    
    async def analyze_goal_comprehensive(
        self, 
        goal: Goal, 
        existing_tasks: List[Task] = None,
        analysis_depth: str = "standard",
        context: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        World-class comprehensive goal analysis using advanced AI.
        
        Args:
            goal: Goal object to analyze
            existing_tasks: Existing tasks for the goal
            analysis_depth: Analysis depth (quick, standard, deep, strategic)
            context: Additional context for analysis
            
        Returns:
            Dict containing comprehensive analysis results, task breakdown, and strategic insights
        """
        start_time = datetime.now()
        logger.info("Starting comprehensive AI goal analysis", 
                   goal_id=str(goal.id), title=goal.title, depth=analysis_depth)
        
        try:
            if self.advanced_mode and hasattr(self, 'goal_analyzer'):
                # Use advanced goal analyzer for comprehensive analysis
                depth_enum = getattr(AnalysisDepth, analysis_depth.upper(), AnalysisDepth.STANDARD)
                analysis_result = await self.goal_analyzer.analyze_goal_comprehensive(
                    goal=goal,
                    existing_tasks=existing_tasks or [],
                    analysis_depth=depth_enum,
                    context=context or {}
                )
                
                # Convert to dict for API response
                result = {
                    "analysis_type": "comprehensive_advanced",
                    "goal_analysis": {
                        "feasibility": {
                            "score": analysis_result.feasibility_score,
                            "level": analysis_result.feasibility_level.value,
                            "success_probability": analysis_result.success_probability,
                            "confidence_interval": analysis_result.confidence_interval
                        },
                        "resources": {
                            "estimated_hours": analysis_result.estimated_total_hours,
                            "required_skills": analysis_result.required_skills,
                            "team_size": analysis_result.team_size_recommendation,
                            "budget_estimate": analysis_result.budget_estimate,
                            "critical_resources": analysis_result.critical_resources
                        },
                        "timeline": {
                            "estimated_days": analysis_result.estimated_duration_days,
                            "optimistic": analysis_result.optimistic_timeline,
                            "pessimistic": analysis_result.pessimistic_timeline,
                            "milestones": analysis_result.critical_milestones
                        },
                        "risks": {
                            "level": analysis_result.risk_level,
                            "identified_risks": analysis_result.identified_risks,
                            "mitigation_strategies": analysis_result.mitigation_strategies,
                            "contingencies": analysis_result.contingency_recommendations
                        },
                        "success_factors": {
                            "key_factors": analysis_result.key_success_factors,
                            "potential_blockers": analysis_result.potential_blockers,
                            "success_metrics": analysis_result.success_metrics,
                            "kpis": analysis_result.kpi_recommendations
                        },
                        "quality": {
                            "scope_clarity": analysis_result.scope_clarity,
                            "requirements_completeness": analysis_result.requirements_completeness,
                            "specificity": analysis_result.goal_specificity,
                            "measurability": analysis_result.measurability_score
                        },
                        "recommendations": {
                            "optimization": analysis_result.optimization_suggestions,
                            "scope_adjustments": analysis_result.scope_adjustments,
                            "implementation": analysis_result.implementation_recommendations,
                            "monitoring": analysis_result.monitoring_recommendations
                        }
                    },
                    "strategic_analysis": {
                        "alignment": analysis_result.strategic_alignment,
                        "business_impact": analysis_result.business_impact,
                        "roi_estimation": analysis_result.roi_estimation,
                        "opportunity_cost": analysis_result.opportunity_cost
                    } if analysis_depth in ["deep", "strategic"] else None,
                    "benchmarks": {
                        "similar_goals": analysis_result.similar_goals_benchmark,
                        "industry_standards": analysis_result.industry_standards,
                        "best_practices": analysis_result.best_practices
                    } if analysis_depth in ["deep", "strategic"] else None,
                    "metadata": {
                        "ai_confidence": analysis_result.ai_confidence,
                        "analysis_methods": analysis_result.analysis_methods_used,
                        "data_sources": analysis_result.data_sources,
                        "limitations": analysis_result.limitations,
                        "analysis_timestamp": analysis_result.analysis_timestamp.isoformat()
                    }
                }
                
                # Update analytics
                self._update_analytics(success=True, response_time=(datetime.now() - start_time).total_seconds())
                
                return result
            else:
                # Fallback to basic analysis
                return await self.analyze_goal_basic(goal, existing_tasks, context)
                
        except Exception as e:
            logger.error("Comprehensive goal analysis failed", error=str(e), goal_id=str(goal.id))
            self._update_analytics(success=False, response_time=(datetime.now() - start_time).total_seconds())
            
            # Fallback to basic analysis
            return await self.analyze_goal_basic(goal, existing_tasks, context)
    
    async def analyze_goal(self, goal: Goal) -> Dict[str, Any]:
        """
        Legacy method - redirects to comprehensive goal analysis.
        
        Args:
            goal: Goal object to analyze
            
        Returns:
            Dict containing analysis results, task breakdown, and insights
        """
        return await self.analyze_goal_comprehensive(goal, analysis_depth="standard")
    
    async def analyze_goal_basic(
        self, 
        goal: Goal, 
        existing_tasks: List[Task] = None,
        context: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Basic goal analysis using standard AI capabilities.
        
        Args:
            goal: Goal object to analyze
            existing_tasks: Existing tasks for the goal
            context: Additional context
            
        Returns:
            Dict containing basic analysis results
        """
        logger.info("Starting basic AI goal analysis", goal_id=str(goal.id), title=goal.title)
        
        prompt = self._create_goal_analysis_prompt(goal)
        
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system", 
                        "content": self._get_system_prompt()
                    },
                    {
                        "role": "user", 
                        "content": prompt
                    }
                ],
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                response_format={"type": "json_object"}
            )
            
            analysis = json.loads(response.choices[0].message.content)
            logger.info("AI goal analysis completed", goal_id=str(goal.id))
            
            return analysis
            
        except Exception as e:
            logger.error("AI goal analysis failed", goal_id=str(goal.id), error=str(e))
            raise
    
    async def generate_tasks(self, goal: Goal, analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Generate detailed task breakdown from goal analysis.
        
        Args:
            goal: Goal object
            analysis: Previous AI analysis results
            
        Returns:
            List of task dictionaries with all required attributes
        """
        logger.info("Generating AI tasks", goal_id=str(goal.id))
        
        prompt = self._create_task_generation_prompt(goal, analysis)
        
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": self._get_task_generation_system_prompt()
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=self.max_tokens,
                temperature=0.6,  # Slightly lower for more consistent task generation
                response_format={"type": "json_object"}
            )
            
            task_data = json.loads(response.choices[0].message.content)
            tasks = task_data.get("tasks", [])
            
            # Validate and enhance task data
            enhanced_tasks = []
            for i, task in enumerate(tasks):
                enhanced_task = self._enhance_task_data(task, goal, i)
                enhanced_tasks.append(enhanced_task)
            
            logger.info("AI task generation completed", 
                       goal_id=str(goal.id), 
                       task_count=len(enhanced_tasks))
            
            return enhanced_tasks
            
        except Exception as e:
            logger.error("AI task generation failed", goal_id=str(goal.id), error=str(e))
            raise
    
    async def generate_dependencies(self, tasks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Generate intelligent task dependencies using AI analysis.
        
        Args:
            tasks: List of task dictionaries
            
        Returns:
            List of dependency dictionaries
        """
        logger.info("Generating AI dependencies", task_count=len(tasks))
        
        prompt = self._create_dependency_analysis_prompt(tasks)
        
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": self._get_dependency_system_prompt()
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=2000,
                temperature=0.3,  # Lower temperature for logical dependencies
                response_format={"type": "json_object"}
            )
            
            dependency_data = json.loads(response.choices[0].message.content)
            dependencies = dependency_data.get("dependencies", [])
            
            logger.info("AI dependency generation completed", 
                       dependency_count=len(dependencies))
            
            return dependencies
            
        except Exception as e:
            logger.error("AI dependency generation failed", error=str(e))
            raise
    
    async def optimize_timeline(self, goal: Goal, tasks: List[Task]) -> Dict[str, Any]:
        """
        AI-powered timeline optimization and scheduling.
        
        Args:
            goal: Goal object
            tasks: List of Task objects
            
        Returns:
            Optimization recommendations and adjusted timeline
        """
        logger.info("Starting AI timeline optimization", goal_id=str(goal.id))
        
        prompt = self._create_timeline_optimization_prompt(goal, tasks)
        
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": self._get_optimization_system_prompt()
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=3000,
                temperature=0.4,
                response_format={"type": "json_object"}
            )
            
            optimization = json.loads(response.choices[0].message.content)
            
            logger.info("AI timeline optimization completed", goal_id=str(goal.id))
            
            return optimization
            
        except Exception as e:
            logger.error("AI timeline optimization failed", goal_id=str(goal.id), error=str(e))
            raise
    
    def _get_system_prompt(self) -> str:
        """Get the main system prompt for goal analysis."""
        return """
        You are an expert AI project manager and strategic planner with deep expertise in:
        - Goal decomposition and SMART criteria analysis
        - Task breakdown and work estimation
        - Risk assessment and mitigation strategies
        - Timeline optimization and critical path analysis
        - Resource allocation and dependency management
        
        Your responses must be in valid JSON format with structured, actionable insights.
        Focus on practical, implementable recommendations with clear reasoning.
        
        Key principles:
        1. Break complex goals into 8-15 manageable tasks
        2. Ensure tasks are specific, measurable, and time-bound
        3. Identify realistic time estimates based on complexity
        4. Highlight potential risks and mitigation strategies
        5. Consider resource constraints and dependencies
        """
    
    def _get_task_generation_system_prompt(self) -> str:
        """System prompt for detailed task generation."""
        return """
        You are an expert task breakdown specialist. Generate detailed, actionable tasks
        that are:
        - Specific and clearly defined
        - Measurable with clear completion criteria
        - Appropriately scoped (not too big or too small)
        - Logically sequenced
        - Realistic in time estimation
        
        Each task should include:
        - Clear title and description
        - Estimated hours (be realistic)
        - Priority level (critical/high/medium/low)
        - Success criteria
        
        Response must be valid JSON with a "tasks" array.
        """
    
    def _get_dependency_system_prompt(self) -> str:
        """System prompt for dependency analysis."""
        return """
        You are an expert in project scheduling and dependency analysis.
        Analyze task relationships and identify logical dependencies.
        
        Focus on:
        - Prerequisites (what must be done before this task)
        - Logical sequencing (natural order of work)
        - Resource conflicts (tasks that can't run simultaneously)
        - Critical path identification
        
        Use finish-to-start dependencies unless there's a specific reason for another type.
        Response must be valid JSON with a "dependencies" array.
        """
    
    def _get_optimization_system_prompt(self) -> str:
        """System prompt for timeline optimization."""
        return """
        You are an expert project scheduler and optimization specialist.
        Analyze the current project timeline and provide recommendations for:
        
        - Schedule compression opportunities
        - Critical path optimization
        - Resource leveling suggestions
        - Risk mitigation strategies
        - Parallel work identification
        
        Provide actionable recommendations with clear business impact.
        Response must be valid JSON with optimization insights.
        """
    
    def _create_goal_analysis_prompt(self, goal: Goal) -> str:
        """Create comprehensive goal analysis prompt."""
        target_date_str = goal.target_date.strftime("%Y-%m-%d") if goal.target_date else "Not specified"
        
        return f"""
        Analyze this goal comprehensively:
        
        **Goal Details:**
        - Title: {goal.title}
        - Description: {goal.description or "No additional description"}
        - Target Date: {target_date_str}
        - Complexity Level: {goal.complexity_level}/10
        - Status: {goal.status}
        
        **Analysis Required:**
        
        1. **SMART Criteria Evaluation**
           - Assess how well this goal meets SMART criteria
           - Identify gaps and improvement opportunities
        
        2. **Scope and Context Analysis**
           - Determine project scope and boundaries
           - Identify key stakeholders and resources needed
           - Assess complexity factors
        
        3. **Risk Assessment**
           - Identify potential challenges and obstacles
           - Assess probability and impact of risks
           - Suggest mitigation strategies
        
        4. **Success Metrics**
           - Define measurable success criteria
           - Suggest KPIs and milestones
        
        5. **Strategic Insights**
           - Provide recommendations for goal achievement
           - Suggest optimization opportunities
        
        Provide response in this JSON format:
        {{
            "smart_analysis": {{
                "specific": {{"score": 0-10, "feedback": "..."}},
                "measurable": {{"score": 0-10, "feedback": "..."}},
                "achievable": {{"score": 0-10, "feedback": "..."}},
                "relevant": {{"score": 0-10, "feedback": "..."}},
                "timeBound": {{"score": 0-10, "feedback": "..."}}
            }},
            "scope_analysis": {{
                "estimated_duration_weeks": 0,
                "complexity_factors": ["..."],
                "key_resources": ["..."],
                "stakeholders": ["..."]
            }},
            "risk_assessment": {{
                "high_risks": [{{"risk": "...", "impact": "...", "mitigation": "..."}}],
                "medium_risks": [{{"risk": "...", "impact": "...", "mitigation": "..."}}],
                "low_risks": [{{"risk": "...", "impact": "...", "mitigation": "..."}}]
            }},
            "success_metrics": {{
                "primary_kpis": ["..."],
                "milestones": [{{"name": "...", "target_date": "...", "criteria": "..."}}]
            }},
            "recommendations": {{
                "immediate_actions": ["..."],
                "optimization_opportunities": ["..."],
                "critical_success_factors": ["..."]
            }}
        }}
        """
    
    def _create_task_generation_prompt(self, goal: Goal, analysis: Dict[str, Any]) -> str:
        """Create detailed task generation prompt."""
        return f"""
        Based on the goal analysis, generate a comprehensive task breakdown:
        
        **Goal:** {goal.title}
        **Description:** {goal.description or "No additional description"}
        **Target Date:** {goal.target_date.strftime("%Y-%m-%d") if goal.target_date else "Not specified"}
        **Analysis Summary:** {json.dumps(analysis.get("scope_analysis", {}), indent=2)}
        
        Generate 8-15 specific, actionable tasks that together will achieve this goal.
        
        **Task Requirements:**
        - Each task should be completable in 2-40 hours
        - Clear, specific titles (not generic)
        - Detailed descriptions with acceptance criteria
        - Realistic time estimates
        - Appropriate priority levels
        
        **Priority Guidelines:**
        - Critical: Must be done first, blocks other work
        - High: Important for success, should be done early
        - Medium: Standard priority, normal sequence
        - Low: Nice to have, can be done later
        
        Provide response in this JSON format:
        {{
            "tasks": [
                {{
                    "title": "Specific task title",
                    "description": "Detailed description with acceptance criteria",
                    "estimated_hours": 8.5,
                    "priority": "high",
                    "category": "planning|development|testing|deployment|review",
                    "success_criteria": ["Criterion 1", "Criterion 2"],
                    "deliverables": ["Deliverable 1", "Deliverable 2"],
                    "notes": "Additional context or considerations"
                }}
            ]
        }}
        """
    
    def _create_dependency_analysis_prompt(self, tasks: List[Dict[str, Any]]) -> str:
        """Create dependency analysis prompt."""
        task_list = "\n".join([
            f"{i+1}. {task['title']} (ID: task_{i+1}) - {task.get('estimated_hours', 0)} hours - {task.get('priority', 'medium')} priority"
            for i, task in enumerate(tasks)
        ])
        
        return f"""
        Analyze these tasks and identify logical dependencies:
        
        **Tasks:**
        {task_list}
        
        **Dependency Analysis Instructions:**
        
        1. **Identify Prerequisites**: What tasks must complete before others can start?
        2. **Logical Sequencing**: What's the natural order of work?
        3. **Parallel Opportunities**: Which tasks can run simultaneously?
        4. **Critical Path**: Which sequence of tasks determines the minimum project duration?
        
        **Dependency Types:**
        - finish_to_start: Task B starts after Task A finishes (most common)
        - start_to_start: Task B starts when Task A starts
        - finish_to_finish: Task B finishes when Task A finishes
        
        **Guidelines:**
        - Don't create dependencies unless there's a clear logical reason
        - Avoid over-constraining the schedule
        - Focus on true prerequisites, not just preferred sequences
        
        Provide response in this JSON format:
        {{
            "dependencies": [
                {{
                    "predecessor_index": 0,
                    "successor_index": 2,
                    "dependency_type": "finish_to_start",
                    "lag_days": 0,
                    "reasoning": "Task 1 must complete before Task 3 can begin because...",
                    "is_critical": true,
                    "confidence": 95
                }}
            ],
            "critical_path": [0, 2, 5, 8],
            "parallel_groups": [[1, 3, 4], [6, 7]],
            "notes": "Overall dependency analysis insights"
        }}
        """
    
    def _create_timeline_optimization_prompt(self, goal: Goal, tasks: List[Task]) -> str:
        """Create timeline optimization prompt."""
        task_summary = "\n".join([
            f"- {task.title}: {task.estimated_hours}h, Status: {task.status}, Priority: {task.priority}"
            for task in tasks
        ])
        
        return f"""
        Optimize the timeline for this project:
        
        **Goal:** {goal.title}
        **Target Date:** {goal.target_date.strftime("%Y-%m-%d") if goal.target_date else "Not specified"}
        **Current Progress:** {goal.progress_percentage}%
        
        **Tasks:**
        {task_summary}
        
        **Optimization Analysis:**
        
        1. **Schedule Compression**: How can we reduce the overall timeline?
        2. **Resource Optimization**: How can we better utilize available time/resources?
        3. **Risk Mitigation**: What schedule risks should be addressed?
        4. **Parallel Work**: What additional tasks can run in parallel?
        5. **Critical Path**: What's the critical path and how can it be optimized?
        
        Provide response in this JSON format:
        {{
            "current_analysis": {{
                "total_estimated_hours": 0,
                "critical_path_duration": 0,
                "bottlenecks": ["..."],
                "schedule_risks": ["..."]
            }},
            "optimizations": {{
                "quick_wins": [{{"action": "...", "impact": "...", "effort": "low|medium|high"}}],
                "schedule_compression": [{{"action": "...", "time_saved": "hours", "risk": "..."}}],
                "resource_optimization": [{{"action": "...", "benefit": "..."}}],
                "parallel_opportunities": [{{"tasks": ["..."], "benefit": "..."}}]
            }},
            "recommendations": {{
                "immediate_actions": ["..."],
                "timeline_adjustments": [{{"task": "...", "adjustment": "...", "reasoning": "..."}}],
                "success_probability": 85,
                "revised_timeline": "X weeks"
            }}
        }}
        """
    
    def _enhance_task_data(self, task: Dict[str, Any], goal: Goal, index: int) -> Dict[str, Any]:
        """Enhance AI-generated task data with additional attributes."""
        return {
            "goal_id": str(goal.id),
            "title": task.get("title", f"Task {index + 1}"),
            "description": task.get("description", ""),
            "estimated_hours": float(task.get("estimated_hours", 4.0)),
            "priority": task.get("priority", "medium").lower(),
            "status": "not_started",
            "completion_percentage": 0,
            "ai_generated": True,
            "ai_confidence": task.get("confidence", 85),
            "category": task.get("category", "general"),
            "success_criteria": task.get("success_criteria", []),
            "deliverables": task.get("deliverables", []),
            "notes": task.get("notes", ""),
        }
    
    async def optimize_timeline_comprehensive(
        self,
        tasks: List[Task],
        dependencies: List[TaskDependency],
        objectives: List[str] = None,
        constraints: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Advanced timeline optimization using multiple algorithms.
        
        Args:
            tasks: List of tasks to optimize
            dependencies: Task dependencies  
            objectives: Optimization objectives
            constraints: Additional constraints
            
        Returns:
            Comprehensive optimization results
        """
        if not self.advanced_mode or not hasattr(self, 'timeline_optimizer'):
            logger.warning("Advanced timeline optimization not available, using basic optimization")
            return await self.optimize_timeline_basic(tasks, dependencies)
        
        try:
            logger.info("Starting comprehensive timeline optimization", 
                       task_count=len(tasks), dependency_count=len(dependencies))
            
            # Convert objectives to enum values
            objective_enums = []
            if objectives:
                from app.services.ai.timeline_optimizer import OptimizationObjective
                for obj in objectives:
                    try:
                        objective_enums.append(getattr(OptimizationObjective, obj.upper()))
                    except AttributeError:
                        logger.warning(f"Unknown optimization objective: {obj}")
                        continue
            
            # Perform comprehensive optimization
            optimization_result = await self.timeline_optimizer.optimize_comprehensive(
                tasks=tasks,
                dependencies=dependencies,
                objectives=objective_enums,
                constraints=constraints or {}
            )
            
            logger.info("Comprehensive timeline optimization completed")
            return optimization_result
            
        except Exception as e:
            logger.error("Advanced timeline optimization failed", error=str(e))
            return await self.optimize_timeline_basic(tasks, dependencies)
    
    async def optimize_timeline_basic(
        self,
        tasks: List[Task],
        dependencies: List[TaskDependency]
    ) -> Dict[str, Any]:
        """
        Basic timeline optimization using AI recommendations.
        
        Args:
            tasks: List of tasks to optimize
            dependencies: Task dependencies
            
        Returns:
            Basic optimization results
        """
        logger.info("Starting basic timeline optimization")
        
        # Create optimization prompt
        prompt = f"""
        Analyze the following project tasks and dependencies to optimize the timeline:
        
        Tasks ({len(tasks)} total):
        {[{"title": t.title, "hours": t.estimated_hours, "priority": t.priority.value} for t in tasks[:10]]}
        
        Dependencies ({len(dependencies)} total):
        {[{"type": d.dependency_type.value, "critical": d.is_critical} for d in dependencies[:10]]}
        
        Provide optimization recommendations including:
        1. Critical path identification
        2. Resource allocation suggestions
        3. Timeline improvements
        4. Risk mitigation strategies
        
        Response format: JSON
        """
        
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a project management expert specializing in timeline optimization."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=2000,
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            
            # Enhance with basic analytics
            result["algorithm"] = "AI-Powered Basic Optimization"
            result["optimization_confidence"] = 75
            result["analysis_timestamp"] = datetime.now().isoformat()
            
            return result
            
        except Exception as e:
            logger.error("Basic timeline optimization failed", error=str(e))
            return {
                "algorithm": "Fallback Basic Optimization",
                "total_duration": sum(t.estimated_hours or 8 for t in tasks),
                "recommendations": ["Review task priorities", "Check for resource conflicts"],
                "optimization_confidence": 50
            }
    
    async def generate_progress_insights(
        self,
        goal: Goal,
        tasks: List[Task],
        completion_data: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Generate AI-powered progress insights and recommendations.
        
        Args:
            goal: Goal being analyzed
            tasks: Current tasks
            completion_data: Progress and completion data
            
        Returns:
            Progress insights and recommendations
        """
        try:
            # Calculate progress metrics
            completed_tasks = [t for t in tasks if t.status == TaskStatus.COMPLETED]
            in_progress_tasks = [t for t in tasks if t.status == TaskStatus.IN_PROGRESS]
            
            total_hours = sum(t.estimated_hours or 8 for t in tasks)
            completed_hours = sum(t.estimated_hours or 8 for t in completed_tasks)
            progress_percentage = (completed_hours / total_hours * 100) if total_hours > 0 else 0
            
            # Use advanced analysis if available
            if self.advanced_mode and hasattr(self, 'multi_model_service'):
                progress_prompt = f"""
                Analyze project progress and provide strategic insights:
                
                Goal: {goal.title}
                Description: {goal.description}
                
                Progress Metrics:
                - Total tasks: {len(tasks)}
                - Completed: {len(completed_tasks)} ({progress_percentage:.1f}%)
                - In progress: {len(in_progress_tasks)}
                - Total estimated hours: {total_hours}
                - Completed hours: {completed_hours}
                
                Recent task completions:
                {[{"title": t.title, "status": t.status.value} for t in tasks[-5:]]}
                
                Provide insights on:
                1. Progress assessment and trajectory
                2. Potential bottlenecks and risks
                3. Optimization opportunities
                4. Timeline predictions
                5. Quality concerns
                6. Resource utilization
                7. Actionable recommendations
                
                Format as structured JSON with detailed analysis.
                """
                
                result = await self.multi_model_service.generate_response(
                    prompt=progress_prompt,
                    temperature=0.4,
                    max_tokens=2000
                )
                
                return {
                    "analysis_type": "advanced_progress_insights",
                    "progress_metrics": {
                        "completion_percentage": progress_percentage,
                        "completed_tasks": len(completed_tasks),
                        "total_tasks": len(tasks),
                        "hours_completed": completed_hours,
                        "hours_remaining": total_hours - completed_hours
                    },
                    "ai_insights": result,
                    "confidence": result.get("confidence", 85),
                    "analysis_timestamp": datetime.now().isoformat()
                }
            else:
                # Basic progress analysis
                return {
                    "analysis_type": "basic_progress_insights",
                    "progress_metrics": {
                        "completion_percentage": progress_percentage,
                        "completed_tasks": len(completed_tasks),
                        "total_tasks": len(tasks),
                        "hours_completed": completed_hours,
                        "hours_remaining": total_hours - completed_hours
                    },
                    "insights": {
                        "status": "on_track" if progress_percentage > 20 else "needs_attention",
                        "recommendations": [
                            "Focus on completing in-progress tasks",
                            "Review priorities for remaining work",
                            "Monitor resource allocation"
                        ]
                    },
                    "confidence": 60,
                    "analysis_timestamp": datetime.now().isoformat()
                }
                
        except Exception as e:
            logger.error("Progress insights generation failed", error=str(e))
            return {
                "analysis_type": "fallback_progress_insights",
                "error": "Analysis temporarily unavailable",
                "basic_metrics": {
                    "total_tasks": len(tasks),
                    "completed_tasks": len([t for t in tasks if t.status == TaskStatus.COMPLETED])
                }
            }
    
    async def generate_risk_assessment(
        self,
        goal: Goal,
        tasks: List[Task],
        dependencies: List[TaskDependency] = None,
        context: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Generate comprehensive risk assessment for goal and tasks.
        
        Args:
            goal: Goal to assess
            tasks: Associated tasks
            dependencies: Task dependencies
            context: Additional context
            
        Returns:
            Risk assessment with mitigation strategies
        """
        try:
            if self.advanced_mode and hasattr(self, 'goal_analyzer'):
                # Use advanced risk analysis
                analysis_result = await self.goal_analyzer.analyze_goal_comprehensive(
                    goal=goal,
                    existing_tasks=tasks,
                    analysis_depth=AnalysisDepth.STANDARD,
                    context=context or {}
                )
                
                return {
                    "assessment_type": "comprehensive_risk_assessment",
                    "overall_risk_level": analysis_result.risk_level,
                    "identified_risks": analysis_result.identified_risks,
                    "mitigation_strategies": analysis_result.mitigation_strategies,
                    "contingency_plans": analysis_result.contingency_recommendations,
                    "risk_metrics": {
                        "high_risks": len([r for r in analysis_result.identified_risks if r.get("impact") == "high"]),
                        "medium_risks": len([r for r in analysis_result.identified_risks if r.get("impact") == "medium"]),
                        "low_risks": len([r for r in analysis_result.identified_risks if r.get("impact") == "low"])
                    },
                    "confidence": analysis_result.ai_confidence,
                    "analysis_timestamp": datetime.now().isoformat()
                }
            else:
                # Basic risk assessment
                risk_factors = []
                
                # Analyze task complexity
                complex_tasks = [t for t in tasks if (t.estimated_hours or 8) > 20]
                if complex_tasks:
                    risk_factors.append({
                        "type": "complexity",
                        "description": f"{len(complex_tasks)} tasks with high complexity",
                        "impact": "medium",
                        "probability": 0.4
                    })
                
                # Analyze dependencies
                if dependencies and len(dependencies) > len(tasks) * 0.5:
                    risk_factors.append({
                        "type": "dependency",
                        "description": "High number of task dependencies",
                        "impact": "medium", 
                        "probability": 0.3
                    })
                
                return {
                    "assessment_type": "basic_risk_assessment",
                    "overall_risk_level": "medium" if risk_factors else "low",
                    "identified_risks": risk_factors,
                    "basic_recommendations": [
                        "Monitor complex tasks closely",
                        "Prepare contingency plans for critical path",
                        "Regular progress reviews"
                    ],
                    "confidence": 60,
                    "analysis_timestamp": datetime.now().isoformat()
                }
                
        except Exception as e:
            logger.error("Risk assessment failed", error=str(e))
            return {
                "assessment_type": "fallback_risk_assessment",
                "overall_risk_level": "unknown",
                "error": "Risk assessment temporarily unavailable"
            }
    
    def _update_analytics(self, success: bool, response_time: float):
        """Update service analytics."""
        self.analytics["requests_processed"] += 1
        
        if success:
            # Update success rate
            total_success = (self.analytics["success_rate"] * (self.analytics["requests_processed"] - 1)) + 1
            self.analytics["success_rate"] = total_success / self.analytics["requests_processed"]
        else:
            self.analytics["error_count"] += 1
            # Update success rate
            total_success = self.analytics["success_rate"] * (self.analytics["requests_processed"] - 1)
            self.analytics["success_rate"] = total_success / self.analytics["requests_processed"]
        
        # Update average response time
        total_time = (self.analytics["average_response_time"] * (self.analytics["requests_processed"] - 1)) + response_time
        self.analytics["average_response_time"] = total_time / self.analytics["requests_processed"]
    
    def get_analytics(self) -> Dict[str, Any]:
        """Get service performance analytics."""
        return {
            **self.analytics,
            "advanced_mode_enabled": self.advanced_mode,
            "uptime": "N/A",  # Could be calculated from service start time
            "last_updated": datetime.now().isoformat()
        }


# Global AI service instance
ai_service = AITaskPlannerService()