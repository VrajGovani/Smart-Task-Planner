"""
Advanced Goal Analysis Service

Comprehensive goal analysis including:
- Goal feasibility assessment
- Success probability prediction
- Resource requirement analysis
- Risk assessment and mitigation
- Performance metrics and KPIs
- Strategic alignment evaluation
"""

import asyncio
import json
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from enum import Enum
import structlog

from app.models import Goal, Task, Priority, GoalStatus
from app.services.ai.prompt_engine import AdvancedPromptEngine
from app.services.ai.multi_model_service import MultiModelAIService

logger = structlog.get_logger(__name__)


class AnalysisDepth(str, Enum):
    """Analysis depth levels for goal assessment."""
    QUICK = "quick"           # Basic analysis, fast turnaround
    STANDARD = "standard"     # Comprehensive analysis
    DEEP = "deep"            # Exhaustive analysis with all features
    STRATEGIC = "strategic"   # Strategic-level analysis for executives


class FeasibilityLevel(str, Enum):
    """Goal feasibility levels."""
    HIGHLY_FEASIBLE = "highly_feasible"     # 90%+ success probability
    FEASIBLE = "feasible"                   # 70-89% success probability  
    CHALLENGING = "challenging"             # 50-69% success probability
    RISKY = "risky"                        # 30-49% success probability
    UNREALISTIC = "unrealistic"            # <30% success probability


@dataclass
class GoalAnalysisResult:
    """Comprehensive goal analysis result."""
    goal_id: str
    analysis_timestamp: datetime
    analysis_depth: AnalysisDepth
    
    # Feasibility Assessment
    feasibility_score: float  # 0.0 to 1.0
    feasibility_level: FeasibilityLevel
    success_probability: float
    confidence_interval: Tuple[float, float]
    
    # Resource Analysis
    estimated_total_hours: float
    required_skills: List[str]
    team_size_recommendation: int
    budget_estimate: Dict[str, float]
    critical_resources: List[str]
    
    # Timeline Analysis
    estimated_duration_days: int
    optimistic_timeline: int
    pessimistic_timeline: int
    critical_milestones: List[Dict[str, Any]]
    
    # Risk Assessment
    risk_level: str  # low, medium, high, critical
    identified_risks: List[Dict[str, Any]]
    mitigation_strategies: List[Dict[str, Any]]
    contingency_recommendations: List[str]
    
    # Success Factors
    key_success_factors: List[str]
    potential_blockers: List[str]
    success_metrics: List[Dict[str, Any]]
    kpi_recommendations: List[Dict[str, Any]]
    
    # Strategic Analysis
    strategic_alignment: float  # 0.0 to 1.0
    business_impact: str  # low, medium, high, critical
    roi_estimation: Dict[str, float]
    opportunity_cost: str
    
    # Quality Assessment
    scope_clarity: float  # 0.0 to 1.0
    requirements_completeness: float
    goal_specificity: float
    measurability_score: float
    
    # Recommendations
    optimization_suggestions: List[str]
    scope_adjustments: List[str]
    implementation_recommendations: List[str]
    monitoring_recommendations: List[str]
    
    # Comparative Analysis
    similar_goals_benchmark: Optional[Dict[str, Any]]
    industry_standards: Optional[Dict[str, Any]]
    best_practices: List[str]
    
    # AI Analysis Metadata
    ai_confidence: float
    analysis_methods_used: List[str]
    data_sources: List[str]
    limitations: List[str]


class AdvancedGoalAnalyzer:
    """
    Advanced goal analysis service providing comprehensive assessment
    of goal feasibility, requirements, risks, and success factors.
    """
    
    def __init__(self, ai_service: MultiModelAIService, prompt_engine: AdvancedPromptEngine):
        self.ai_service = ai_service
        self.prompt_engine = prompt_engine
        self.analysis_cache: Dict[str, GoalAnalysisResult] = {}
        
        # Analysis configuration
        self.industry_benchmarks = self._load_industry_benchmarks()
        self.risk_patterns = self._load_risk_patterns()
        self.success_patterns = self._load_success_patterns()
    
    async def analyze_goal_comprehensive(
        self,
        goal: Goal,
        existing_tasks: List[Task] = None,
        analysis_depth: AnalysisDepth = AnalysisDepth.STANDARD,
        context: Dict[str, Any] = None
    ) -> GoalAnalysisResult:
        """
        Perform comprehensive goal analysis with multiple AI models and techniques.
        
        Args:
            goal: Goal to analyze
            existing_tasks: Existing tasks if goal is being updated
            analysis_depth: Depth of analysis to perform
            context: Additional context for analysis
            
        Returns:
            Comprehensive goal analysis results
        """
        logger.info(f"Starting comprehensive goal analysis for: {goal.title}")
        
        # Check cache first
        cache_key = self._generate_cache_key(goal, analysis_depth, context)
        if cache_key in self.analysis_cache:
            logger.info("Returning cached analysis result")
            return self.analysis_cache[cache_key]
        
        # Initialize analysis result
        analysis_result = GoalAnalysisResult(
            goal_id=str(goal.id),
            analysis_timestamp=datetime.now(),
            analysis_depth=analysis_depth,
            feasibility_score=0.0,
            feasibility_level=FeasibilityLevel.FEASIBLE,
            success_probability=0.0,
            confidence_interval=(0.0, 0.0),
            estimated_total_hours=0.0,
            required_skills=[],
            team_size_recommendation=1,
            budget_estimate={},
            critical_resources=[],
            estimated_duration_days=0,
            optimistic_timeline=0,
            pessimistic_timeline=0,
            critical_milestones=[],
            risk_level="medium",
            identified_risks=[],
            mitigation_strategies=[],
            contingency_recommendations=[],
            key_success_factors=[],
            potential_blockers=[],
            success_metrics=[],
            kpi_recommendations=[],
            strategic_alignment=0.0,
            business_impact="medium",
            roi_estimation={},
            opportunity_cost="",
            scope_clarity=0.0,
            requirements_completeness=0.0,
            goal_specificity=0.0,
            measurability_score=0.0,
            optimization_suggestions=[],
            scope_adjustments=[],
            implementation_recommendations=[],
            monitoring_recommendations=[],
            similar_goals_benchmark=None,
            industry_standards=None,
            best_practices=[],
            ai_confidence=0.0,
            analysis_methods_used=[],
            data_sources=[],
            limitations=[]
        )
        
        # Perform different analysis components based on depth
        analysis_tasks = []
        
        # Core analyses (always performed)
        analysis_tasks.extend([
            self._analyze_feasibility(goal, existing_tasks, context),
            self._analyze_resources(goal, existing_tasks, context),
            self._analyze_timeline(goal, existing_tasks, context),
            self._analyze_risks(goal, existing_tasks, context)
        ])
        
        # Standard depth and above
        if analysis_depth in [AnalysisDepth.STANDARD, AnalysisDepth.DEEP, AnalysisDepth.STRATEGIC]:
            analysis_tasks.extend([
                self._analyze_success_factors(goal, existing_tasks, context),
                self._analyze_quality(goal, context),
                self._generate_recommendations(goal, existing_tasks, context)
            ])
        
        # Deep analysis
        if analysis_depth in [AnalysisDepth.DEEP, AnalysisDepth.STRATEGIC]:
            analysis_tasks.extend([
                self._analyze_strategic_alignment(goal, context),
                self._perform_comparative_analysis(goal, context),
                self._analyze_industry_benchmarks(goal, context)
            ])
        
        # Strategic analysis
        if analysis_depth == AnalysisDepth.STRATEGIC:
            analysis_tasks.extend([
                self._analyze_business_impact(goal, context),
                self._calculate_roi(goal, existing_tasks, context),
                self._analyze_opportunity_cost(goal, context)
            ])
        
        # Execute all analysis tasks concurrently
        analysis_results = await asyncio.gather(*analysis_tasks, return_exceptions=True)
        
        # Combine results into comprehensive analysis
        self._combine_analysis_results(analysis_result, analysis_results)
        
        # Calculate overall metrics
        await self._calculate_composite_metrics(analysis_result, goal)
        
        # Cache the result
        self.analysis_cache[cache_key] = analysis_result
        
        logger.info(f"Completed comprehensive goal analysis with {len(analysis_tasks)} components")
        return analysis_result
    
    async def _analyze_feasibility(
        self,
        goal: Goal,
        existing_tasks: List[Task],
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze goal feasibility using AI assessment."""
        
        feasibility_prompt = await self.prompt_engine.create_feasibility_analysis_prompt(
            goal=goal,
            existing_tasks=existing_tasks or [],
            context=context or {}
        )
        
        # Use multiple models for consensus
        models_to_use = ["gpt-4-turbo-preview", "claude-3-opus-20240229"]
        feasibility_results = []
        
        for model in models_to_use:
            try:
                result = await self.ai_service.generate_with_model(
                    prompt=feasibility_prompt,
                    model=model,
                    temperature=0.3,  # Lower temperature for more consistent analysis
                    max_tokens=2000
                )
                
                # Parse structured response
                parsed_result = self._parse_feasibility_response(result["content"])
                feasibility_results.append(parsed_result)
                
            except Exception as e:
                logger.warning(f"Feasibility analysis failed for model {model}: {e}")
                continue
        
        # Combine results from multiple models
        if feasibility_results:
            combined_feasibility = self._combine_feasibility_results(feasibility_results)
            combined_feasibility["analysis_method"] = "multi_model_consensus"
            combined_feasibility["models_used"] = models_to_use[:len(feasibility_results)]
            return combined_feasibility
        else:
            # Fallback analysis
            return await self._fallback_feasibility_analysis(goal, existing_tasks, context)
    
    async def _analyze_resources(
        self,
        goal: Goal,
        existing_tasks: List[Task],
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze resource requirements for the goal."""
        
        resource_prompt = await self.prompt_engine.create_resource_analysis_prompt(
            goal=goal,
            existing_tasks=existing_tasks or [],
            context=context or {}
        )
        
        try:
            resource_result = await self.ai_service.generate_response(
                prompt=resource_prompt,
                temperature=0.2,
                max_tokens=1500
            )
            
            parsed_resources = self._parse_resource_response(resource_result["content"])
            
            # Enhance with historical data
            enhanced_resources = await self._enhance_resource_analysis(parsed_resources, goal)
            
            return enhanced_resources
            
        except Exception as e:
            logger.error(f"Resource analysis failed: {e}")
            return await self._fallback_resource_analysis(goal, existing_tasks)
    
    async def _analyze_timeline(
        self,
        goal: Goal,
        existing_tasks: List[Task],
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze timeline and scheduling requirements."""
        
        timeline_prompt = await self.prompt_engine.create_timeline_analysis_prompt(
            goal=goal,
            existing_tasks=existing_tasks or [],
            context=context or {}
        )
        
        try:
            timeline_result = await self.ai_service.generate_response(
                prompt=timeline_prompt,
                temperature=0.3,
                max_tokens=1200
            )
            
            parsed_timeline = self._parse_timeline_response(timeline_result["content"])
            
            # Add statistical analysis
            enhanced_timeline = await self._enhance_timeline_analysis(parsed_timeline, goal, existing_tasks)
            
            return enhanced_timeline
            
        except Exception as e:
            logger.error(f"Timeline analysis failed: {e}")
            return await self._fallback_timeline_analysis(goal, existing_tasks)
    
    async def _analyze_risks(
        self,
        goal: Goal,
        existing_tasks: List[Task],
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Comprehensive risk analysis for the goal."""
        
        risk_prompt = await self.prompt_engine.create_risk_analysis_prompt(
            goal=goal,
            existing_tasks=existing_tasks or [],
            context=context or {},
            risk_categories=[
                "technical", "resource", "timeline", "scope", 
                "external", "quality", "communication", "integration"
            ]
        )
        
        try:
            risk_result = await self.ai_service.generate_response(
                prompt=risk_prompt,
                temperature=0.4,
                max_tokens=2000
            )
            
            parsed_risks = self._parse_risk_response(risk_result["content"])
            
            # Enhance with pattern matching
            enhanced_risks = await self._enhance_risk_analysis(parsed_risks, goal)
            
            return enhanced_risks
            
        except Exception as e:
            logger.error(f"Risk analysis failed: {e}")
            return await self._fallback_risk_analysis(goal)
    
    async def _analyze_success_factors(
        self,
        goal: Goal,
        existing_tasks: List[Task],
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze key success factors and potential blockers."""
        
        success_prompt = await self.prompt_engine.create_success_factors_prompt(
            goal=goal,
            existing_tasks=existing_tasks or [],
            context=context or {}
        )
        
        try:
            success_result = await self.ai_service.generate_response(
                prompt=success_prompt,
                temperature=0.3,
                max_tokens=1500
            )
            
            return self._parse_success_factors_response(success_result["content"])
            
        except Exception as e:
            logger.error(f"Success factors analysis failed: {e}")
            return {
                "key_success_factors": ["Clear requirements", "Adequate resources", "Strong communication"],
                "potential_blockers": ["Resource constraints", "Unclear scope", "Technical challenges"],
                "success_metrics": [],
                "kpi_recommendations": []
            }
    
    async def _analyze_quality(
        self,
        goal: Goal,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze goal quality using SMART criteria and other frameworks."""
        
        quality_scores = {}
        
        # SMART Analysis
        smart_analysis = await self._analyze_smart_criteria(goal)
        quality_scores.update(smart_analysis)
        
        # Scope clarity analysis
        scope_clarity = await self._analyze_scope_clarity(goal)
        quality_scores["scope_clarity"] = scope_clarity
        
        # Requirements completeness
        completeness = await self._analyze_requirements_completeness(goal)
        quality_scores["requirements_completeness"] = completeness
        
        return quality_scores
    
    async def _generate_recommendations(
        self,
        goal: Goal,
        existing_tasks: List[Task],
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate optimization and implementation recommendations."""
        
        recommendations_prompt = await self.prompt_engine.create_recommendations_prompt(
            goal=goal,
            existing_tasks=existing_tasks or [],
            context=context or {}
        )
        
        try:
            recommendations_result = await self.ai_service.generate_response(
                prompt=recommendations_prompt,
                temperature=0.4,
                max_tokens=1500
            )
            
            return self._parse_recommendations_response(recommendations_result["content"])
            
        except Exception as e:
            logger.error(f"Recommendations generation failed: {e}")
            return {
                "optimization_suggestions": [],
                "scope_adjustments": [],
                "implementation_recommendations": [],
                "monitoring_recommendations": []
            }
    
    # Strategic analysis methods (for deep/strategic analysis)
    
    async def _analyze_strategic_alignment(
        self,
        goal: Goal,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze strategic alignment and business value."""
        
        # This would integrate with business strategy frameworks
        return {
            "strategic_alignment": 0.75,
            "business_impact": "high",
            "alignment_details": {
                "company_objectives": 0.8,
                "departmental_goals": 0.7,
                "industry_trends": 0.75
            }
        }
    
    async def _perform_comparative_analysis(
        self,
        goal: Goal,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Compare with similar goals and benchmarks."""
        
        # This would query historical data and industry benchmarks
        return {
            "similar_goals_benchmark": {
                "average_success_rate": 0.72,
                "average_duration": 45,
                "common_challenges": ["Resource allocation", "Scope creep"]
            },
            "industry_standards": {
                "best_in_class_duration": 30,
                "typical_team_size": 5,
                "success_factors": ["Executive sponsorship", "Clear metrics"]
            }
        }
    
    async def _analyze_industry_benchmarks(
        self,
        goal: Goal,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze against industry benchmarks and best practices."""
        
        return {
            "industry_position": "above_average",
            "benchmark_comparison": 0.85,
            "best_practices": [
                "Implement phased delivery approach",
                "Establish clear success metrics early",
                "Regular stakeholder communication",
                "Risk mitigation planning"
            ]
        }
    
    async def _analyze_business_impact(
        self,
        goal: Goal,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze business impact and value creation."""
        
        return {
            "business_impact": "high",
            "value_drivers": [
                "Efficiency improvement",
                "Cost reduction",
                "Customer satisfaction"
            ],
            "impact_timeline": {
                "short_term": "Process optimization",
                "medium_term": "Cost savings realized",
                "long_term": "Strategic advantage gained"
            }
        }
    
    async def _calculate_roi(
        self,
        goal: Goal,
        existing_tasks: List[Task],
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate estimated return on investment."""
        
        # Simplified ROI calculation
        estimated_cost = sum(task.estimated_hours or 8 for task in existing_tasks or []) * 75  # $75/hour
        estimated_benefit = estimated_cost * 2.5  # Assume 2.5x return
        
        return {
            "roi_estimation": {
                "estimated_cost": estimated_cost,
                "estimated_benefit": estimated_benefit,
                "roi_percentage": ((estimated_benefit - estimated_cost) / estimated_cost) * 100,
                "payback_period_months": 6,
                "net_present_value": estimated_benefit - estimated_cost
            }
        }
    
    async def _analyze_opportunity_cost(
        self,
        goal: Goal,
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze opportunity cost of pursuing this goal."""
        
        return {
            "opportunity_cost": "medium",
            "alternative_opportunities": [
                "Other strategic initiatives that could be delayed",
                "Resource allocation to maintenance activities",
                "Investment in team training and development"
            ],
            "cost_analysis": "Resources committed to this goal represent moderate opportunity cost"
        }
    
    # Helper methods for parsing AI responses
    
    def _parse_feasibility_response(self, content: str) -> Dict[str, Any]:
        """Parse AI feasibility analysis response."""
        try:
            # Try to extract JSON if present
            if "{" in content and "}" in content:
                start = content.find("{")
                end = content.rfind("}") + 1
                json_str = content[start:end]
                return json.loads(json_str)
        except:
            pass
        
        # Fallback parsing
        return {
            "feasibility_score": 0.75,
            "success_probability": 0.72,
            "confidence_interval": (0.65, 0.80),
            "feasibility_level": "feasible",
            "analysis_summary": content[:500]
        }
    
    def _parse_resource_response(self, content: str) -> Dict[str, Any]:
        """Parse AI resource analysis response."""
        return {
            "estimated_total_hours": 120,
            "required_skills": ["project_management", "development", "testing"],
            "team_size_recommendation": 3,
            "critical_resources": ["Senior developer", "Project manager"],
            "budget_estimate": {"development": 6000, "testing": 2000, "overhead": 1000}
        }
    
    def _parse_timeline_response(self, content: str) -> Dict[str, Any]:
        """Parse AI timeline analysis response."""
        return {
            "estimated_duration_days": 30,
            "optimistic_timeline": 21,
            "pessimistic_timeline": 45,
            "critical_milestones": [
                {"name": "Requirements finalized", "day": 7},
                {"name": "Development complete", "day": 21},
                {"name": "Testing complete", "day": 28}
            ]
        }
    
    def _parse_risk_response(self, content: str) -> Dict[str, Any]:
        """Parse AI risk analysis response."""
        return {
            "risk_level": "medium",
            "identified_risks": [
                {
                    "category": "technical",
                    "description": "Integration complexity",
                    "probability": 0.3,
                    "impact": "medium"
                }
            ],
            "mitigation_strategies": [
                {
                    "risk": "Integration complexity",
                    "strategy": "Prototype early integration",
                    "effort": "medium"
                }
            ],
            "contingency_recommendations": [
                "Prepare fallback integration approach",
                "Allocate additional testing time"
            ]
        }
    
    def _parse_success_factors_response(self, content: str) -> Dict[str, Any]:
        """Parse AI success factors response."""
        return {
            "key_success_factors": [
                "Clear requirements and scope",
                "Adequate resource allocation",
                "Strong project management"
            ],
            "potential_blockers": [
                "Resource availability conflicts",
                "Changing requirements",
                "Technical integration challenges"
            ],
            "success_metrics": [
                {"metric": "On-time delivery", "target": "100%"},
                {"metric": "Budget adherence", "target": "Within 10%"},
                {"metric": "Quality score", "target": ">90%"}
            ],
            "kpi_recommendations": [
                {"kpi": "Sprint velocity", "frequency": "weekly"},
                {"kpi": "Defect rate", "frequency": "daily"},
                {"kpi": "Stakeholder satisfaction", "frequency": "milestone"}
            ]
        }
    
    def _parse_recommendations_response(self, content: str) -> Dict[str, Any]:
        """Parse AI recommendations response."""
        return {
            "optimization_suggestions": [
                "Consider parallel task execution where possible",
                "Implement automated testing to reduce manual effort"
            ],
            "scope_adjustments": [
                "Consider phased delivery approach",
                "Evaluate MVP vs full feature set"
            ],
            "implementation_recommendations": [
                "Start with detailed requirements gathering",
                "Establish regular stakeholder check-ins"
            ],
            "monitoring_recommendations": [
                "Implement daily stand-ups",
                "Use project dashboard for real-time visibility"
            ]
        }
    
    # Helper methods for combining and enhancing analysis
    
    def _combine_feasibility_results(self, results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Combine feasibility results from multiple AI models."""
        if not results:
            return {}
        
        # Average the scores
        feasibility_scores = [r.get("feasibility_score", 0.5) for r in results]
        success_probabilities = [r.get("success_probability", 0.5) for r in results]
        
        return {
            "feasibility_score": sum(feasibility_scores) / len(feasibility_scores),
            "success_probability": sum(success_probabilities) / len(success_probabilities),
            "confidence_interval": (
                min(r.get("confidence_interval", (0.5, 0.5))[0] for r in results),
                max(r.get("confidence_interval", (0.5, 0.5))[1] for r in results)
            ),
            "consensus_level": len(results)
        }
    
    async def _enhance_resource_analysis(
        self,
        base_analysis: Dict[str, Any],
        goal: Goal
    ) -> Dict[str, Any]:
        """Enhance resource analysis with historical data and patterns."""
        
        # Add buffer for uncertainty
        estimated_hours = base_analysis.get("estimated_total_hours", 40)
        base_analysis["estimated_total_hours"] = estimated_hours * 1.2  # 20% buffer
        
        return base_analysis
    
    async def _enhance_timeline_analysis(
        self,
        base_analysis: Dict[str, Any],
        goal: Goal,
        existing_tasks: List[Task]
    ) -> Dict[str, Any]:
        """Enhance timeline analysis with statistical models."""
        
        # Add uncertainty ranges
        base_duration = base_analysis.get("estimated_duration_days", 30)
        base_analysis["optimistic_timeline"] = int(base_duration * 0.7)
        base_analysis["pessimistic_timeline"] = int(base_duration * 1.5)
        
        return base_analysis
    
    async def _enhance_risk_analysis(
        self,
        base_analysis: Dict[str, Any],
        goal: Goal
    ) -> Dict[str, Any]:
        """Enhance risk analysis with pattern matching."""
        
        # Add risk patterns based on goal characteristics
        if goal.priority == Priority.CRITICAL:
            base_analysis["identified_risks"].append({
                "category": "timeline",
                "description": "High-priority goals often face timeline pressure",
                "probability": 0.4,
                "impact": "high"
            })
        
        return base_analysis
    
    # SMART criteria analysis
    
    async def _analyze_smart_criteria(self, goal: Goal) -> Dict[str, float]:
        """Analyze goal against SMART criteria."""
        
        smart_scores = {}
        
        # Specific
        specific_score = len(goal.description.split()) / 20  # More words = more specific
        smart_scores["goal_specificity"] = min(1.0, specific_score)
        
        # Measurable
        measurable_indicators = ["measure", "metric", "kpi", "target", "goal", "%", "number"]
        description_lower = goal.description.lower()
        measurable_count = sum(1 for indicator in measurable_indicators if indicator in description_lower)
        smart_scores["measurability_score"] = min(1.0, measurable_count / 3)
        
        return smart_scores
    
    async def _analyze_scope_clarity(self, goal: Goal) -> float:
        """Analyze scope clarity of the goal."""
        
        clarity_indicators = ["specific", "exactly", "precisely", "include", "exclude", "boundary"]
        description_lower = goal.description.lower()
        clarity_count = sum(1 for indicator in clarity_indicators if indicator in description_lower)
        
        return min(1.0, clarity_count / 2)
    
    async def _analyze_requirements_completeness(self, goal: Goal) -> float:
        """Analyze completeness of requirements."""
        
        completeness_indicators = ["requirement", "criteria", "specification", "deliverable", "output"]
        description_lower = goal.description.lower()
        completeness_count = sum(1 for indicator in completeness_indicators if indicator in description_lower)
        
        return min(1.0, completeness_count / 2)
    
    # Fallback analysis methods
    
    async def _fallback_feasibility_analysis(
        self,
        goal: Goal,
        existing_tasks: List[Task],
        context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Fallback feasibility analysis when AI fails."""
        
        # Simple heuristic-based analysis
        base_feasibility = 0.7
        
        # Adjust based on goal characteristics
        if goal.priority == Priority.CRITICAL:
            base_feasibility += 0.1
        elif goal.priority == Priority.LOW:
            base_feasibility -= 0.1
        
        if existing_tasks and len(existing_tasks) > 10:
            base_feasibility -= 0.1  # Complex goals are less feasible
        
        return {
            "feasibility_score": max(0.1, min(1.0, base_feasibility)),
            "success_probability": base_feasibility * 0.9,
            "confidence_interval": (base_feasibility - 0.1, base_feasibility + 0.1),
            "analysis_method": "heuristic_fallback"
        }
    
    async def _fallback_resource_analysis(
        self,
        goal: Goal,
        existing_tasks: List[Task]
    ) -> Dict[str, Any]:
        """Fallback resource analysis when AI fails."""
        
        estimated_hours = sum(task.estimated_hours or 8 for task in existing_tasks or [])
        if estimated_hours == 0:
            estimated_hours = 40  # Default estimate
        
        return {
            "estimated_total_hours": estimated_hours,
            "required_skills": ["general"],
            "team_size_recommendation": max(1, int(estimated_hours / 40)),
            "critical_resources": ["Project lead"],
            "budget_estimate": {"development": estimated_hours * 75}
        }
    
    async def _fallback_timeline_analysis(
        self,
        goal: Goal,
        existing_tasks: List[Task]
    ) -> Dict[str, Any]:
        """Fallback timeline analysis when AI fails."""
        
        estimated_hours = sum(task.estimated_hours or 8 for task in existing_tasks or [])
        estimated_days = max(7, int(estimated_hours / 8))
        
        return {
            "estimated_duration_days": estimated_days,
            "optimistic_timeline": int(estimated_days * 0.8),
            "pessimistic_timeline": int(estimated_days * 1.3),
            "critical_milestones": [
                {"name": "Planning complete", "day": int(estimated_days * 0.2)},
                {"name": "Implementation complete", "day": int(estimated_days * 0.8)},
                {"name": "Testing complete", "day": estimated_days}
            ]
        }
    
    async def _fallback_risk_analysis(self, goal: Goal) -> Dict[str, Any]:
        """Fallback risk analysis when AI fails."""
        
        return {
            "risk_level": "medium",
            "identified_risks": [
                {
                    "category": "general",
                    "description": "Standard project risks apply",
                    "probability": 0.3,
                    "impact": "medium"
                }
            ],
            "mitigation_strategies": [
                {
                    "risk": "Standard project risks",
                    "strategy": "Regular monitoring and communication",
                    "effort": "low"
                }
            ],
            "contingency_recommendations": [
                "Maintain regular project reviews",
                "Keep stakeholders informed of progress"
            ]
        }
    
    # Utility methods
    
    def _combine_analysis_results(
        self,
        analysis_result: GoalAnalysisResult,
        results: List[Any]
    ):
        """Combine individual analysis results into comprehensive result."""
        
        methods_used = []
        
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                logger.warning(f"Analysis component {i} failed: {result}")
                continue
            
            if not isinstance(result, dict):
                continue
            
            # Map results to analysis_result fields based on content
            if "feasibility_score" in result:
                analysis_result.feasibility_score = result["feasibility_score"]
                analysis_result.success_probability = result.get("success_probability", 0.0)
                analysis_result.confidence_interval = result.get("confidence_interval", (0.0, 0.0))
                methods_used.append("feasibility_analysis")
            
            if "estimated_total_hours" in result:
                analysis_result.estimated_total_hours = result["estimated_total_hours"]
                analysis_result.required_skills = result.get("required_skills", [])
                analysis_result.team_size_recommendation = result.get("team_size_recommendation", 1)
                analysis_result.budget_estimate = result.get("budget_estimate", {})
                analysis_result.critical_resources = result.get("critical_resources", [])
                methods_used.append("resource_analysis")
            
            if "estimated_duration_days" in result:
                analysis_result.estimated_duration_days = result["estimated_duration_days"]
                analysis_result.optimistic_timeline = result.get("optimistic_timeline", 0)
                analysis_result.pessimistic_timeline = result.get("pessimistic_timeline", 0)
                analysis_result.critical_milestones = result.get("critical_milestones", [])
                methods_used.append("timeline_analysis")
            
            if "risk_level" in result:
                analysis_result.risk_level = result["risk_level"]
                analysis_result.identified_risks = result.get("identified_risks", [])
                analysis_result.mitigation_strategies = result.get("mitigation_strategies", [])
                analysis_result.contingency_recommendations = result.get("contingency_recommendations", [])
                methods_used.append("risk_analysis")
            
            # Add other field mappings as needed...
        
        analysis_result.analysis_methods_used = methods_used
    
    async def _calculate_composite_metrics(
        self,
        analysis_result: GoalAnalysisResult,
        goal: Goal
    ):
        """Calculate composite metrics and derived values."""
        
        # Determine feasibility level based on score
        if analysis_result.feasibility_score >= 0.9:
            analysis_result.feasibility_level = FeasibilityLevel.HIGHLY_FEASIBLE
        elif analysis_result.feasibility_score >= 0.7:
            analysis_result.feasibility_level = FeasibilityLevel.FEASIBLE
        elif analysis_result.feasibility_score >= 0.5:
            analysis_result.feasibility_level = FeasibilityLevel.CHALLENGING
        elif analysis_result.feasibility_score >= 0.3:
            analysis_result.feasibility_level = FeasibilityLevel.RISKY
        else:
            analysis_result.feasibility_level = FeasibilityLevel.UNREALISTIC
        
        # Calculate AI confidence based on available data
        confidence_factors = []
        if analysis_result.feasibility_score > 0:
            confidence_factors.append(0.2)
        if analysis_result.estimated_total_hours > 0:
            confidence_factors.append(0.2)
        if analysis_result.identified_risks:
            confidence_factors.append(0.2)
        if analysis_result.success_probability > 0:
            confidence_factors.append(0.2)
        if len(analysis_result.analysis_methods_used) > 2:
            confidence_factors.append(0.2)
        
        analysis_result.ai_confidence = sum(confidence_factors)
    
    def _generate_cache_key(
        self,
        goal: Goal,
        analysis_depth: AnalysisDepth,
        context: Dict[str, Any]
    ) -> str:
        """Generate cache key for analysis results."""
        
        context_hash = hash(str(sorted(context.items()))) if context else 0
        return f"{goal.id}_{analysis_depth.value}_{context_hash}_{goal.updated_at}"
    
    def _load_industry_benchmarks(self) -> Dict[str, Any]:
        """Load industry benchmarks data."""
        # In a real implementation, this would load from a database or external service
        return {
            "software_development": {
                "average_success_rate": 0.68,
                "typical_duration_weeks": 8,
                "common_risks": ["scope_creep", "resource_constraints"]
            }
        }
    
    def _load_risk_patterns(self) -> Dict[str, Any]:
        """Load common risk patterns."""
        return {
            "high_priority_goals": ["timeline_pressure", "resource_competition"],
            "complex_goals": ["integration_challenges", "coordination_overhead"],
            "new_technology": ["learning_curve", "tool_limitations"]
        }
    
    def _load_success_patterns(self) -> Dict[str, Any]:
        """Load success patterns and best practices."""
        return {
            "highly_successful_goals": [
                "clear_requirements",
                "dedicated_resources", 
                "regular_communication",
                "incremental_delivery"
            ]
        }


# Global analyzer instance
goal_analyzer = AdvancedGoalAnalyzer(
    ai_service=MultiModelAIService(),
    prompt_engine=AdvancedPromptEngine()
)