"""
Advanced Prompt Engineering Templates

Sophisticated prompt templates for different AI tasks with context awareness,
few-shot learning examples, and domain-specific optimizations.
"""

from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from enum import Enum
import json


class PromptType(str, Enum):
    """Types of AI prompts available."""
    GOAL_ANALYSIS = "goal_analysis"
    TASK_GENERATION = "task_generation"
    DEPENDENCY_MAPPING = "dependency_mapping"
    TIMELINE_OPTIMIZATION = "timeline_optimization"
    RISK_ASSESSMENT = "risk_assessment"
    PROGRESS_ANALYSIS = "progress_analysis"


class AdvancedPromptEngine:
    """
    Advanced prompt engineering system with context awareness,
    few-shot learning, and domain-specific optimizations.
    """
    
    def __init__(self):
        self.domain_knowledge = self._load_domain_knowledge()
        self.few_shot_examples = self._load_few_shot_examples()
    
    def generate_prompt(
        self, 
        prompt_type: PromptType, 
        context: Dict[str, Any],
        complexity_level: int = 5,
        domain: Optional[str] = None
    ) -> str:
        """
        Generate an optimized prompt based on type, context, and complexity.
        
        Args:
            prompt_type: Type of prompt to generate
            context: Context data for the prompt
            complexity_level: Goal complexity (1-10)
            domain: Specific domain (tech, business, personal, etc.)
            
        Returns:
            Optimized prompt string
        """
        base_prompt = self._get_base_prompt(prompt_type)
        
        # Add domain-specific context
        if domain:
            domain_context = self.domain_knowledge.get(domain, {})
            base_prompt = self._inject_domain_context(base_prompt, domain_context)
        
        # Add few-shot examples for complex goals
        if complexity_level >= 7:
            examples = self.few_shot_examples.get(prompt_type, [])
            if examples:
                base_prompt = self._add_few_shot_examples(base_prompt, examples)
        
        # Inject context variables
        prompt = base_prompt.format(**context)
        
        return prompt
    
    def _get_base_prompt(self, prompt_type: PromptType) -> str:
        """Get base prompt template for the given type."""
        
        prompts = {
            PromptType.GOAL_ANALYSIS: self._get_goal_analysis_prompt(),
            PromptType.TASK_GENERATION: self._get_task_generation_prompt(),
            PromptType.DEPENDENCY_MAPPING: self._get_dependency_mapping_prompt(),
            PromptType.TIMELINE_OPTIMIZATION: self._get_timeline_optimization_prompt(),
            PromptType.RISK_ASSESSMENT: self._get_risk_assessment_prompt(),
            PromptType.PROGRESS_ANALYSIS: self._get_progress_analysis_prompt(),
        }
        
        return prompts.get(prompt_type, "")
    
    def _get_goal_analysis_prompt(self) -> str:
        """Advanced goal analysis prompt with SMART criteria and strategic thinking."""
        return """
You are an expert strategic planner and project management consultant with 15+ years of experience. 
Your expertise spans multiple industries including technology, business, healthcare, and education.

GOAL TO ANALYZE:
Title: {title}
Description: {description}
Target Date: {target_date}
Complexity Level: {complexity_level}/10
Domain: {domain}

ANALYSIS FRAMEWORK:

1. SMART CRITERIA DEEP DIVE
   For each criterion, provide:
   - Current score (1-10)
   - Detailed assessment
   - Specific improvement recommendations
   - Success probability impact

2. STRATEGIC CONTEXT ANALYSIS
   - Market/industry considerations
   - Competitive landscape factors
   - Resource availability assessment
   - Stakeholder impact analysis

3. COMPLEXITY DECOMPOSITION
   - Technical complexity factors
   - Organizational complexity factors
   - Timeline complexity factors
   - Risk complexity factors

4. SUCCESS PATHWAY IDENTIFICATION
   - Critical success factors (top 5)
   - Key milestones and checkpoints
   - Decision points and dependencies
   - Resource allocation priorities

5. RISK & OPPORTUNITY ASSESSMENT
   - High-impact risks with mitigation strategies
   - Strategic opportunities to leverage
   - Contingency planning recommendations
   - Early warning indicators

RESPONSE FORMAT:
Provide a comprehensive JSON response with the following structure:

{{
    "smart_analysis": {{
        "specific": {{
            "score": 0-10,
            "assessment": "Detailed evaluation...",
            "improvements": ["Specific recommendations..."],
            "success_impact": "How this affects success probability"
        }},
        "measurable": {{...similar structure...}},
        "achievable": {{...similar structure...}},
        "relevant": {{...similar structure...}},
        "time_bound": {{...similar structure...}}
    }},
    "strategic_context": {{
        "market_factors": ["Factor 1", "Factor 2"],
        "competitive_landscape": "Analysis of competitive environment",
        "resource_requirements": {{
            "financial": "Budget considerations",
            "human": "Team and skill requirements", 
            "technical": "Technology and tools needed",
            "time": "Time investment analysis"
        }},
        "stakeholder_map": [
            {{"name": "Stakeholder", "influence": "high/medium/low", "interest": "high/medium/low"}}
        ]
    }},
    "complexity_breakdown": {{
        "technical_complexity": {{"score": 0-10, "factors": ["..."]}},
        "organizational_complexity": {{"score": 0-10, "factors": ["..."]}},
        "timeline_complexity": {{"score": 0-10, "factors": ["..."]}},
        "overall_complexity_assessment": "Comprehensive complexity analysis"
    }},
    "success_pathway": {{
        "critical_success_factors": [
            {{"factor": "Factor name", "priority": "critical/high/medium", "description": "Why this is critical"}}
        ],
        "key_milestones": [
            {{"milestone": "Milestone name", "target_date": "YYYY-MM-DD", "success_criteria": ["Criterion 1", "Criterion 2"]}}
        ],
        "decision_points": [
            {{"decision": "Decision to make", "timeline": "Week X", "criteria": "Decision criteria"}}
        ],
        "resource_priorities": ["Priority 1", "Priority 2", "Priority 3"]
    }},
    "risk_opportunity_assessment": {{
        "critical_risks": [
            {{"risk": "Risk description", "probability": "high/medium/low", "impact": "high/medium/low", "mitigation": "Mitigation strategy"}}
        ],
        "strategic_opportunities": [
            {{"opportunity": "Opportunity description", "potential_value": "Value proposition", "action_required": "What to do"}}
        ],
        "contingency_plans": [
            {{"scenario": "What if scenario", "response": "Planned response"}}
        ],
        "early_warning_indicators": ["Indicator 1", "Indicator 2"]
    }},
    "recommendations": {{
        "immediate_actions": ["Action 1", "Action 2"],
        "strategic_priorities": ["Priority 1", "Priority 2"],
        "success_probability": 0-100,
        "estimated_timeline": "X weeks/months",
        "confidence_level": 0-100
    }}
}}

Focus on actionable insights and practical recommendations. Be specific and avoid generic advice.
"""

    def _get_task_generation_prompt(self) -> str:
        """Advanced task generation with work breakdown structure principles."""
        return """
You are an expert project manager specializing in work breakdown structures (WBS) and task decomposition.
Your expertise includes Agile methodologies, traditional project management, and hybrid approaches.

GOAL CONTEXT:
{goal_context}

ANALYSIS INSIGHTS:
{analysis_summary}

TASK GENERATION REQUIREMENTS:

1. WORK BREAKDOWN STRUCTURE
   - Create 8-15 specific, actionable tasks
   - Follow WBS principles (100% rule, mutually exclusive, progressive elaboration)
   - Ensure each task is outcome-focused, not activity-focused

2. TASK CHARACTERISTICS
   - Specific: Clear, unambiguous outcomes
   - Measurable: Definable completion criteria
   - Appropriately Sized: 2-40 hours each (sweet spot: 4-20 hours)
   - Outcome-Focused: What will be delivered, not just what will be done

3. ESTIMATION METHODOLOGY
   - Use three-point estimation (optimistic, most likely, pessimistic)
   - Consider complexity, uncertainty, and dependencies
   - Account for rework, testing, and review time
   - Include buffer for unknown unknowns

4. PRIORITIZATION FRAMEWORK
   - Critical: Blocks other work, high business value, high risk if delayed
   - High: Important for success, should be done early
   - Medium: Standard priority, normal sequence
   - Low: Nice to have, can be deferred

5. RISK-AWARE PLANNING
   - Identify tasks with high uncertainty
   - Consider dependency risks
   - Plan for potential scope changes
   - Include validation and feedback loops

RESPONSE FORMAT:
{{
    "task_breakdown_methodology": {{
        "approach": "Methodology used (Agile, Waterfall, Hybrid)",
        "decomposition_principle": "How tasks were broken down",
        "estimation_method": "Estimation approach used"
    }},
    "tasks": [
        {{
            "title": "Specific, outcome-focused task title",
            "description": "Detailed description with acceptance criteria",
            "estimated_hours": {{
                "optimistic": 6,
                "most_likely": 10,
                "pessimistic": 16,
                "calculated": 10.7
            }},
            "priority": "critical|high|medium|low",
            "category": "planning|design|development|testing|deployment|review|research",
            "complexity_factors": ["Factor 1", "Factor 2"],
            "success_criteria": [
                "Specific, measurable criterion",
                "Another clear success measure"
            ],
            "deliverables": ["Tangible output 1", "Tangible output 2"],
            "dependencies": ["Dependency on other tasks"],
            "risks": [
                {{"risk": "Potential issue", "mitigation": "How to address"}}
            ],
            "validation_method": "How completion will be verified",
            "notes": "Additional context or considerations",
            "skills_required": ["Skill 1", "Skill 2"],
            "confidence_level": 85
        }}
    ],
    "task_summary": {{
        "total_estimated_hours": {{
            "optimistic": 120,
            "most_likely": 180,
            "pessimistic": 250
        }},
        "critical_path_tasks": [0, 3, 7, 12],
        "parallel_opportunities": [[1, 2, 4], [5, 6], [8, 9, 10]],
        "high_risk_tasks": [3, 7],
        "early_wins": [0, 1, 2],
        "dependencies_count": 15
    }},
    "recommendations": {{
        "execution_strategy": "Recommended approach for task execution",
        "resource_allocation": "How to allocate team resources",
        "timeline_considerations": "Key timeline factors to watch",
        "quality_gates": ["Quality checkpoint 1", "Quality checkpoint 2"],
        "success_factors": ["Key factor for success 1", "Key factor for success 2"]
    }}
}}

Ensure all tasks contribute directly to the goal achievement. Avoid generic or placeholder tasks.
Focus on value delivery and measurable outcomes.
"""

    def _get_dependency_mapping_prompt(self) -> str:
        """Advanced dependency analysis with critical path methodology."""
        return """
You are an expert project scheduler with deep knowledge of Critical Path Method (CPM), 
Program Evaluation and Review Technique (PERT), and dependency analysis.

TASKS TO ANALYZE:
{tasks_summary}

DEPENDENCY ANALYSIS FRAMEWORK:

1. LOGICAL DEPENDENCY TYPES
   - Mandatory (hard logic): Technical or physical constraints
   - Discretionary (soft logic): Preferred sequences, best practices
   - External: Dependencies on external parties or events
   - Resource-based: Limited resource conflicts

2. DEPENDENCY RELATIONSHIPS
   - Finish-to-Start (FS): Most common, Task B starts after Task A finishes
   - Start-to-Start (SS): Task B starts when Task A starts (parallel work)
   - Finish-to-Finish (FF): Task B finishes when Task A finishes
   - Start-to-Finish (SF): Rare, Task B finishes when Task A starts

3. CRITICAL PATH ANALYSIS
   - Identify the longest path through the project
   - Calculate earliest start/finish times
   - Calculate latest start/finish times
   - Determine float (slack) for each task

4. OPTIMIZATION OPPORTUNITIES
   - Fast-tracking: Overlapping sequential activities
   - Crashing: Adding resources to critical path activities
   - Resource leveling: Smoothing resource usage
   - Dependency breaking: Reducing unnecessary constraints

ANALYSIS INSTRUCTIONS:
- Only create dependencies where there's a clear logical relationship
- Avoid over-constraining the schedule with unnecessary dependencies
- Consider resource conflicts and availability
- Identify opportunities for parallel execution
- Focus on value-driven sequencing

RESPONSE FORMAT:
{{
    "dependency_analysis": {{
        "methodology": "CPM/PERT analysis approach",
        "total_dependencies": 12,
        "dependency_types_used": ["finish_to_start", "start_to_start"],
        "analysis_confidence": 90
    }},
    "dependencies": [
        {{
            "predecessor_index": 0,
            "successor_index": 3,
            "dependency_type": "finish_to_start",
            "lag_days": 0,
            "dependency_category": "mandatory|discretionary|external|resource",
            "reasoning": "Detailed explanation of why this dependency exists",
            "is_critical": true,
            "risk_level": "high|medium|low",
            "optimization_potential": "Can this dependency be optimized?",
            "confidence": 95
        }}
    ],
    "critical_path_analysis": {{
        "critical_path": [0, 3, 7, 11],
        "critical_path_duration": 45,
        "total_float_analysis": {{
            "zero_float_tasks": [0, 3, 7, 11],
            "high_float_tasks": [2, 5, 9],
            "negative_float_tasks": []
        }},
        "bottleneck_tasks": [
            {{"task_index": 7, "bottleneck_reason": "Resource constraint", "impact": "2 days delay"}}
        ]
    }},
    "optimization_recommendations": {{
        "fast_tracking_opportunities": [
            {{"tasks": [3, 4], "potential_savings": "3 days", "risk": "Quality impact"}}
        ],
        "resource_optimization": [
            {{"recommendation": "Add designer to Task 3", "impact": "1 day savings", "cost": "Medium"}}
        ],
        "dependency_simplification": [
            {{"current_dependency": "Task 5 -> Task 8", "alternative": "Remove dependency", "benefit": "Parallel execution"}}
        ],
        "parallel_execution_opportunities": [
            {{"task_group": [1, 2, 4], "duration_impact": "Save 5 days", "resource_requirement": "2 additional team members"}}
        ]
    }},
    "risk_assessment": {{
        "dependency_risks": [
            {{"risk": "External API dependency", "tasks_affected": [5, 6], "mitigation": "Early API testing"}}
        ],
        "schedule_risks": [
            {{"risk": "Resource unavailability", "probability": "medium", "impact": "high", "mitigation": "Cross-training team members"}}
        ],
        "contingency_recommendations": ["Backup plan 1", "Backup plan 2"]
    }},
    "execution_strategy": {{
        "phases": [
            {{"phase": "Foundation", "tasks": [0, 1, 2], "duration": "2 weeks", "focus": "Setup and planning"}},
            {{"phase": "Development", "tasks": [3, 4, 5, 6], "duration": "4 weeks", "focus": "Core development"}},
            {{"phase": "Integration", "tasks": [7, 8, 9], "duration": "2 weeks", "focus": "Integration and testing"}},
            {{"phase": "Deployment", "tasks": [10, 11], "duration": "1 week", "focus": "Launch preparation"}}
        ],
        "milestone_checkpoints": [
            {{"milestone": "Foundation Complete", "tasks": [0, 1, 2], "success_criteria": ["Criterion 1", "Criterion 2"]}}
        ]
    }}
}}

Focus on creating a realistic, executable schedule that maximizes value delivery while minimizing risk.
"""

    def _get_timeline_optimization_prompt(self) -> str:
        """Advanced timeline optimization with multiple strategies."""
        return """
You are an expert schedule optimization consultant with expertise in lean project management,
agile methodologies, and advanced scheduling techniques.

CURRENT PROJECT STATE:
{project_summary}

OPTIMIZATION OBJECTIVES:
1. Minimize total project duration
2. Maximize resource utilization
3. Reduce schedule risk
4. Maintain quality standards
5. Optimize cost-effectiveness

OPTIMIZATION TECHNIQUES TO CONSIDER:

1. SCHEDULE COMPRESSION
   - Fast-tracking: Parallel execution of sequential activities
   - Crashing: Adding resources to critical path activities
   - Scope optimization: Deferring non-critical features
   - Process improvement: Eliminating waste and inefficiencies

2. RESOURCE OPTIMIZATION
   - Resource leveling: Smoothing resource demand
   - Resource allocation: Optimal skill-task matching
   - Cross-training: Increasing resource flexibility
   - External resources: Strategic outsourcing

3. RISK MITIGATION
   - Buffer management: Strategic time buffers
   - Alternative paths: Backup execution routes
   - Early risk detection: Proactive monitoring
   - Contingency planning: Prepared responses

4. VALUE OPTIMIZATION
   - Pareto analysis: 80/20 rule application
   - Value stream mapping: Identifying value-add activities
   - Lean principles: Waste elimination
   - Incremental delivery: Early value realization

RESPONSE FORMAT:
{{
    "current_analysis": {{
        "baseline_duration": "{total_duration} weeks",
        "critical_path_duration": "{critical_duration} weeks",
        "resource_utilization": "{utilization}%",
        "schedule_efficiency": "{efficiency}%",
        "risk_level": "high|medium|low",
        "key_constraints": ["Constraint 1", "Constraint 2"],
        "bottlenecks": [
            {{"bottleneck": "Resource/Process bottleneck", "impact": "X days delay", "affected_tasks": [1, 3, 5]}}
        ]
    }},
    "optimization_strategies": {{
        "quick_wins": [
            {{
                "strategy": "Specific optimization action",
                "implementation": "How to implement this",
                "time_savings": "X days",
                "effort_required": "low|medium|high",
                "risk_level": "low|medium|high",
                "resource_impact": "Resource implications",
                "confidence": 85
            }}
        ],
        "schedule_compression": [
            {{
                "technique": "Fast-tracking|Crashing|Scope-optimization",
                "description": "Detailed description of the technique",
                "tasks_affected": [2, 4, 6],
                "duration_reduction": "X days",
                "cost_impact": "$X or effort description",
                "quality_risk": "Risk to quality",
                "implementation_complexity": "low|medium|high",
                "success_probability": 75
            }}
        ],
        "resource_optimization": [
            {{
                "optimization": "Resource allocation change",
                "current_state": "How resources are currently allocated",
                "proposed_state": "How resources should be allocated",
                "benefits": ["Benefit 1", "Benefit 2"],
                "implementation_steps": ["Step 1", "Step 2"],
                "timeline": "Implementation timeline"
            }}
        ],
        "process_improvements": [
            {{
                "improvement": "Process improvement description",
                "current_process": "How it's currently done",
                "improved_process": "How it should be done",
                "efficiency_gain": "X% improvement",
                "change_effort": "Effort required to implement"
            }}
        ]
    }},
    "risk_mitigation": {{
        "schedule_risks": [
            {{
                "risk": "Specific schedule risk",
                "probability": "high|medium|low",
                "impact": "high|medium|low",
                "early_indicators": ["Warning sign 1", "Warning sign 2"],
                "mitigation_strategy": "How to prevent/address",
                "contingency_plan": "What to do if it happens"
            }}
        ],
        "buffer_strategy": {{
            "project_buffer": "X days at project end",
            "feeding_buffers": [
                {{"task_chain": [1, 2, 3], "buffer": "2 days", "rationale": "Why this buffer is needed"}}
            ],
            "buffer_management": "How to manage and consume buffers"
        }}
    }},
    "implementation_roadmap": {{
        "phase_1_immediate": {{
            "timeline": "Week 1-2",
            "actions": ["Immediate action 1", "Immediate action 2"],
            "expected_impact": "Expected improvement",
            "success_metrics": ["Metric 1", "Metric 2"]
        }},
        "phase_2_short_term": {{
            "timeline": "Week 3-6",
            "actions": ["Short-term action 1", "Short-term action 2"],
            "expected_impact": "Expected improvement",
            "dependencies": ["Dependency 1", "Dependency 2"]
        }},
        "phase_3_ongoing": {{
            "timeline": "Throughout project",
            "actions": ["Ongoing action 1", "Ongoing action 2"],
            "monitoring_approach": "How to monitor effectiveness"
        }}
    }},
    "success_metrics": {{
        "duration_targets": {{
            "baseline": "{baseline} weeks",
            "optimistic": "{optimistic} weeks",
            "realistic": "{realistic} weeks",
            "confidence_level": 80
        }},
        "quality_targets": ["Quality metric 1", "Quality metric 2"],
        "resource_efficiency": "Target utilization rate",
        "risk_tolerance": "Acceptable risk level",
        "value_delivery": "Expected value delivery timeline"
    }},
    "recommendations": {{
        "top_priorities": ["Priority 1", "Priority 2", "Priority 3"],
        "implementation_sequence": ["What to do first", "What to do second"],
        "success_factors": ["Critical factor 1", "Critical factor 2"],
        "monitoring_plan": "How to track optimization success",
        "adjustment_triggers": ["When to adjust the plan", "What conditions require changes"]
    }}
}}

Focus on practical, implementable optimizations with clear business value and manageable risk.
"""

    def _get_risk_assessment_prompt(self) -> str:
        """Comprehensive risk assessment with quantitative analysis."""
        return """
You are a senior risk management consultant with expertise in project risk assessment,
quantitative risk analysis, and risk mitigation strategies.

PROJECT CONTEXT:
{project_context}

RISK ASSESSMENT FRAMEWORK:

1. RISK IDENTIFICATION
   - Technical risks: Technology, complexity, integration
   - Schedule risks: Dependencies, resource availability, external factors
   - Resource risks: Skills, availability, productivity
   - External risks: Market, regulatory, stakeholder
   - Quality risks: Defects, rework, performance

2. RISK QUANTIFICATION
   - Probability assessment (0-100%)
   - Impact assessment (1-10 scale)
   - Risk score = Probability × Impact
   - Expected monetary value (if applicable)
   - Schedule impact assessment

3. RISK PRIORITIZATION
   - High risks: Score > 7, immediate attention required
   - Medium risks: Score 4-7, monitoring and mitigation needed
   - Low risks: Score < 4, awareness and basic mitigation

4. MITIGATION STRATEGIES
   - Avoid: Eliminate the risk cause
   - Mitigate: Reduce probability or impact
   - Transfer: Insurance, contracts, outsourcing
   - Accept: Acknowledge and monitor

RESPONSE FORMAT:
{{
    "risk_assessment_summary": {{
        "total_risks_identified": 15,
        "high_risks": 3,
        "medium_risks": 7,
        "low_risks": 5,
        "overall_risk_level": "medium",
        "confidence_level": 85
    }},
    "risk_categories": {{
        "technical_risks": [
            {{
                "risk_id": "TECH-001",
                "risk": "Specific technical risk description",
                "probability": 30,
                "impact": 8,
                "risk_score": 2.4,
                "affected_tasks": [3, 5, 7],
                "schedule_impact": "2-5 days delay",
                "cost_impact": "Medium",
                "early_indicators": ["Warning sign 1", "Warning sign 2"],
                "root_causes": ["Cause 1", "Cause 2"],
                "mitigation_strategy": {{
                    "approach": "mitigate",
                    "actions": ["Action 1", "Action 2"],
                    "timeline": "Implement by week 2",
                    "cost": "Low",
                    "effectiveness": 80,
                    "responsible_party": "Technical lead"
                }},
                "contingency_plan": "What to do if risk occurs",
                "monitoring_approach": "How to track this risk"
            }}
        ],
        "schedule_risks": [...],
        "resource_risks": [...],
        "external_risks": [...],
        "quality_risks": [...]
    }},
    "critical_path_risks": [
        {{
            "risk": "Risk affecting critical path",
            "critical_tasks_affected": [1, 4, 8],
            "potential_delay": "3-7 days",
            "cascade_effects": ["Effect 1", "Effect 2"],
            "prevention_actions": ["Prevention 1", "Prevention 2"],
            "fast_recovery_options": ["Recovery option 1", "Recovery option 2"]
        }}
    ],
    "risk_mitigation_plan": {{
        "immediate_actions": [
            {{
                "action": "Immediate mitigation action",
                "target_risks": ["TECH-001", "SCHED-003"],
                "timeline": "Week 1",
                "resources_required": "Resources needed",
                "success_criteria": "How to measure success"
            }}
        ],
        "ongoing_monitoring": [
            {{
                "monitoring_activity": "Regular risk review",
                "frequency": "Weekly",
                "participants": ["Role 1", "Role 2"],
                "escalation_triggers": ["Trigger 1", "Trigger 2"],
                "reporting_method": "How risks are reported"
            }}
        ],
        "contingency_reserves": {{
            "schedule_buffer": "5 days",
            "budget_reserve": "15% of total cost",
            "resource_backup": "Backup resource plan",
            "scope_flexibility": "Features that can be deferred"
        }}
    }},
    "risk_response_strategies": {{
        "high_priority_responses": [
            {{
                "risk_category": "Technical",
                "strategy": "Mitigation approach",
                "investment_required": "Time/money investment",
                "expected_reduction": "Risk reduction percentage",
                "implementation_complexity": "low|medium|high"
            }}
        ],
        "risk_transfer_opportunities": [
            {{
                "risk": "Risk to transfer",
                "transfer_method": "Insurance/contract/outsourcing",
                "cost_benefit": "Cost vs benefit analysis"
            }}
        ]
    }},
    "success_scenarios": {{
        "best_case": {{
            "conditions": ["Condition 1", "Condition 2"],
            "probability": 25,
            "outcomes": ["Positive outcome 1", "Positive outcome 2"],
            "acceleration_opportunities": ["Opportunity 1", "Opportunity 2"]
        }},
        "most_likely": {{
            "conditions": ["Condition 1", "Condition 2"],
            "probability": 60,
            "outcomes": ["Expected outcome 1", "Expected outcome 2"],
            "key_assumptions": ["Assumption 1", "Assumption 2"]
        }},
        "worst_case": {{
            "conditions": ["Condition 1", "Condition 2"],
            "probability": 15,
            "outcomes": ["Negative outcome 1", "Negative outcome 2"],
            "recovery_strategies": ["Recovery 1", "Recovery 2"]
        }}
    }},
    "recommendations": {{
        "top_risk_priorities": ["Priority 1", "Priority 2", "Priority 3"],
        "investment_recommendations": ["Investment 1", "Investment 2"],
        "governance_structure": "Recommended risk governance",
        "decision_gates": ["Decision point 1", "Decision point 2"],
        "success_factors": ["Factor 1", "Factor 2"]
    }}
}}

Provide specific, actionable risk insights with clear business impact and practical mitigation strategies.
"""

    def _get_progress_analysis_prompt(self) -> str:
        """Advanced progress analysis and performance optimization."""
        return """
You are an expert project performance analyst with deep knowledge of earned value management,
agile metrics, and continuous improvement methodologies.

CURRENT PROJECT STATUS:
{progress_context}

ANALYSIS FRAMEWORK:

1. PERFORMANCE METRICS
   - Schedule Performance Index (SPI)
   - Cost Performance Index (CPI) if applicable
   - Velocity and throughput analysis
   - Quality metrics and defect rates
   - Team productivity indicators

2. TREND ANALYSIS
   - Performance trajectory over time
   - Leading vs lagging indicators
   - Seasonal or cyclical patterns
   - Predictive forecasting

3. ROOT CAUSE ANALYSIS
   - Performance bottlenecks identification
   - Process inefficiencies
   - Resource utilization issues
   - Communication and collaboration gaps

4. OPTIMIZATION OPPORTUNITIES
   - Process improvements
   - Resource reallocation
   - Workflow optimization
   - Tool and technology leverage

RESPONSE FORMAT:
{{
    "progress_summary": {{
        "overall_health": "green|yellow|red",
        "completion_percentage": 65,
        "schedule_status": "on_track|at_risk|delayed",
        "trend_direction": "improving|stable|declining",
        "confidence_level": 85
    }},
    "performance_metrics": {{
        "schedule_performance": {{
            "planned_completion": 70,
            "actual_completion": 65,
            "variance": -5,
            "spi": 0.93,
            "projected_completion_date": "2024-03-15",
            "delay_risk": "medium"
        }},
        "productivity_metrics": {{
            "tasks_completed_per_week": 3.2,
            "average_task_duration": 12.5,
            "quality_first_pass": 85,
            "rework_percentage": 15,
            "team_velocity": "stable"
        }},
        "resource_utilization": {{
            "team_capacity_usage": 87,
            "skill_utilization_balance": "good",
            "bottleneck_resources": ["Senior developer", "Designer"],
            "idle_time_percentage": 8
        }}
    }},
    "trend_analysis": {{
        "velocity_trend": {{
            "last_4_weeks": [2.8, 3.1, 3.4, 3.2],
            "trend": "slightly_improving",
            "forecast": 3.3,
            "confidence": 75
        }},
        "quality_trend": {{
            "defect_rate_trend": "improving",
            "customer_satisfaction": "stable",
            "technical_debt": "increasing_slowly"
        }},
        "team_performance": {{
            "collaboration_effectiveness": "good",
            "communication_quality": "improving",
            "morale_indicators": "stable"
        }}
    }},
    "bottleneck_analysis": {{
        "current_bottlenecks": [
            {{
                "bottleneck": "Code review process",
                "impact": "20% slowdown in delivery",
                "affected_tasks": [5, 7, 9],
                "root_causes": ["Limited reviewers", "Complex changes"],
                "solutions": ["Add reviewer", "Smaller PRs"],
                "implementation_effort": "low"
            }}
        ],
        "emerging_bottlenecks": [
            {{
                "potential_bottleneck": "Testing environment availability",
                "risk_level": "medium",
                "prevention_actions": ["Action 1", "Action 2"]
            }}
        ]
    }},
    "optimization_recommendations": {{
        "immediate_improvements": [
            {{
                "improvement": "Process optimization",
                "description": "Detailed description of improvement",
                "expected_impact": "15% productivity increase",
                "implementation_time": "1 week",
                "effort_required": "low",
                "success_probability": 90
            }}
        ],
        "process_optimizations": [
            {{
                "process": "Current process name",
                "current_efficiency": 70,
                "target_efficiency": 85,
                "optimization_steps": ["Step 1", "Step 2"],
                "tools_needed": ["Tool 1", "Tool 2"],
                "training_required": "Training description"
            }}
        ],
        "resource_optimizations": [
            {{
                "optimization": "Resource allocation change",
                "current_allocation": "How resources are allocated",
                "recommended_allocation": "How to reallocate",
                "expected_benefits": ["Benefit 1", "Benefit 2"],
                "change_complexity": "low|medium|high"
            }}
        ]
    }},
    "predictive_forecasting": {{
        "completion_scenarios": {{
            "optimistic": {{
                "completion_date": "2024-02-28",
                "probability": 25,
                "conditions_required": ["Condition 1", "Condition 2"]
            }},
            "most_likely": {{
                "completion_date": "2024-03-15",
                "probability": 60,
                "assumptions": ["Assumption 1", "Assumption 2"]
            }},
            "pessimistic": {{
                "completion_date": "2024-03-30",
                "probability": 15,
                "risk_factors": ["Risk 1", "Risk 2"]
            }}
        }},
        "milestone_forecasts": [
            {{
                "milestone": "Alpha release",
                "forecasted_date": "2024-02-15",
                "confidence": 80,
                "critical_dependencies": ["Dependency 1", "Dependency 2"]
            }}
        ]
    }},
    "actionable_insights": {{
        "immediate_actions": [
            {{
                "action": "Specific action to take",
                "rationale": "Why this action is needed",
                "timeline": "When to implement",
                "owner": "Who should do it",
                "success_metrics": ["How to measure success"]
            }}
        ],
        "strategic_adjustments": [
            {{
                "adjustment": "Strategic change needed",
                "business_rationale": "Why this change makes sense",
                "implementation_plan": ["Phase 1", "Phase 2"],
                "change_impact": "Impact on team and project"
            }}
        ],
        "monitoring_enhancements": [
            {{
                "enhancement": "Monitoring improvement",
                "current_gap": "What's missing now",
                "proposed_solution": "How to address the gap",
                "implementation_cost": "low|medium|high"
            }}
        ]
    }},
    "success_recommendations": {{
        "continue_doing": ["Strength 1", "Strength 2"],
        "start_doing": ["New practice 1", "New practice 2"],
        "stop_doing": ["Ineffective practice 1", "Ineffective practice 2"],
        "key_focus_areas": ["Focus area 1", "Focus area 2"],
        "decision_points": ["Decision needed 1", "Decision needed 2"]
    }}
}}

Focus on actionable insights that drive immediate improvement and long-term success.
"""

    def _load_domain_knowledge(self) -> Dict[str, Dict[str, Any]]:
        """Load domain-specific knowledge for different project types."""
        return {
            "technology": {
                "common_risks": ["Technical debt", "Integration complexity", "Scalability issues"],
                "typical_phases": ["Planning", "Architecture", "Development", "Testing", "Deployment"],
                "key_metrics": ["Code quality", "Performance", "Security", "Maintainability"],
                "success_factors": ["Clear requirements", "Agile practices", "Continuous integration"]
            },
            "business": {
                "common_risks": ["Market changes", "Regulatory compliance", "Stakeholder alignment"],
                "typical_phases": ["Strategy", "Analysis", "Implementation", "Launch", "Optimization"],
                "key_metrics": ["ROI", "Customer satisfaction", "Market share", "Revenue impact"],
                "success_factors": ["Executive sponsorship", "Change management", "Clear communication"]
            },
            "personal": {
                "common_risks": ["Motivation decline", "Time management", "Skill gaps"],
                "typical_phases": ["Goal setting", "Planning", "Execution", "Review", "Adjustment"],
                "key_metrics": ["Progress consistency", "Skill development", "Goal achievement"],
                "success_factors": ["Clear motivation", "Regular review", "Support system"]
            }
        }
    
    def _load_few_shot_examples(self) -> Dict[PromptType, List[Dict[str, Any]]]:
        """Load few-shot learning examples for complex scenarios."""
        return {
            PromptType.GOAL_ANALYSIS: [
                {
                    "input": "Build mobile app for food delivery in 3 months",
                    "output": "Complex analysis with technical, market, and operational considerations"
                }
            ],
            PromptType.TASK_GENERATION: [
                {
                    "input": "E-commerce platform development",
                    "output": "Comprehensive task breakdown with detailed WBS"
                }
            ]
        }
    
    def _inject_domain_context(self, prompt: str, domain_context: Dict[str, Any]) -> str:
        """Inject domain-specific context into prompt."""
        domain_section = f"""
DOMAIN-SPECIFIC CONTEXT:
- Common Risks: {', '.join(domain_context.get('common_risks', []))}
- Typical Phases: {', '.join(domain_context.get('typical_phases', []))}
- Key Success Factors: {', '.join(domain_context.get('success_factors', []))}

"""
        return domain_section + prompt
    
    def _add_few_shot_examples(self, prompt: str, examples: List[Dict[str, Any]]) -> str:
        """Add few-shot examples to prompt for complex scenarios."""
        examples_section = "\nFEW-SHOT EXAMPLES:\n"
        for i, example in enumerate(examples[:2]):  # Limit to 2 examples
            examples_section += f"Example {i+1}: {example['input']} -> {example['output']}\n"
        
        return prompt + examples_section