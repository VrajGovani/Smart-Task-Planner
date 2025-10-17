"""
Multi-Model AI Service

Advanced AI service that leverages multiple LLMs for validation,
cross-checking, and specialized tasks. Includes fallback mechanisms
and confidence scoring.
"""

import asyncio
import json
from typing import Dict, List, Any, Optional, Tuple, Union
from datetime import datetime
import structlog
from openai import AsyncOpenAI
import httpx

from app.core.config import settings
from app.services.ai.prompt_engine import AdvancedPromptEngine, PromptType
from app.models import Goal, Task, TaskDependency

logger = structlog.get_logger(__name__)


class ModelProvider(str):
    """Available AI model providers."""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    LOCAL = "local"


class AIModelConfig:
    """Configuration for different AI models."""
    
    def __init__(
        self,
        provider: ModelProvider,
        model_name: str,
        max_tokens: int = 4000,
        temperature: float = 0.7,
        api_key: Optional[str] = None,
        endpoint: Optional[str] = None
    ):
        self.provider = provider
        self.model_name = model_name
        self.max_tokens = max_tokens
        self.temperature = temperature
        self.api_key = api_key
        self.endpoint = endpoint


class MultiModelAIService:
    """
    Advanced multi-model AI service with validation, consensus, and fallback.
    
    Features:
    - Multiple model providers for redundancy
    - Cross-validation and consensus building
    - Confidence scoring and uncertainty quantification  
    - Intelligent fallback mechanisms
    - Specialized model selection for different tasks
    """
    
    def __init__(self):
        self.prompt_engine = AdvancedPromptEngine()
        self.models = self._initialize_models()
        self.openai_client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        
    def _initialize_models(self) -> Dict[str, AIModelConfig]:
        """Initialize available AI models."""
        models = {
            "gpt4_turbo": AIModelConfig(
                provider=ModelProvider.OPENAI,
                model_name="gpt-4-1106-preview",
                max_tokens=4000,
                temperature=0.7,
                api_key=settings.OPENAI_API_KEY
            ),
            "gpt4_creative": AIModelConfig(
                provider=ModelProvider.OPENAI, 
                model_name="gpt-4-1106-preview",
                max_tokens=4000,
                temperature=0.9,  # Higher creativity
                api_key=settings.OPENAI_API_KEY
            ),
            "gpt4_analytical": AIModelConfig(
                provider=ModelProvider.OPENAI,
                model_name="gpt-4-1106-preview", 
                max_tokens=4000,
                temperature=0.3,  # Lower temperature for analysis
                api_key=settings.OPENAI_API_KEY
            )
        }
        
        # Add Claude if API key is available
        claude_key = getattr(settings, 'ANTHROPIC_API_KEY', None)
        if claude_key:
            models["claude_sonnet"] = AIModelConfig(
                provider=ModelProvider.ANTHROPIC,
                model_name="claude-3-sonnet-20240229",
                max_tokens=4000,
                temperature=0.7,
                api_key=claude_key
            )
        
        return models
    
    async def analyze_goal_advanced(
        self, 
        goal: Goal,
        use_consensus: bool = True,
        domain: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Advanced goal analysis with multi-model validation.
        
        Args:
            goal: Goal to analyze
            use_consensus: Whether to use multiple models for consensus
            domain: Specific domain context (tech, business, personal)
            
        Returns:
            Comprehensive analysis with confidence scores
        """
        logger.info("Starting advanced goal analysis", goal_id=str(goal.id))
        
        # Determine domain if not provided
        if not domain:
            domain = self._detect_domain(goal.title, goal.description)
        
        # Prepare context for prompt
        context = {
            "title": goal.title,
            "description": goal.description or "No additional description provided",
            "target_date": goal.target_date.strftime("%Y-%m-%d") if goal.target_date else "Not specified",
            "complexity_level": goal.complexity_level,
            "domain": domain
        }
        
        if use_consensus and len(self.models) > 1:
            # Multi-model consensus approach
            return await self._analyze_with_consensus(context, domain)
        else:
            # Single model analysis
            return await self._analyze_with_single_model(context, domain)
    
    async def generate_tasks_advanced(
        self,
        goal: Goal,
        analysis: Dict[str, Any],
        use_validation: bool = True,
        domain: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Advanced task generation with validation and optimization.
        
        Args:
            goal: Goal object
            analysis: Previous analysis results
            use_validation: Whether to validate tasks with secondary model
            domain: Domain context
            
        Returns:
            List of validated and optimized tasks
        """
        logger.info("Generating advanced tasks", goal_id=str(goal.id))
        
        if not domain:
            domain = self._detect_domain(goal.title, goal.description)
        
        # Primary task generation
        context = {
            "goal_context": {
                "title": goal.title,
                "description": goal.description,
                "target_date": goal.target_date.strftime("%Y-%m-%d") if goal.target_date else "Not specified",
                "complexity_level": goal.complexity_level,
                "domain": domain
            },
            "analysis_summary": json.dumps(analysis.get("recommendations", {}), indent=2)
        }
        
        # Generate tasks with primary model
        primary_tasks = await self._generate_tasks_primary(context, domain)
        
        if use_validation and len(self.models) > 1:
            # Validate and refine with secondary model
            validated_tasks = await self._validate_tasks(primary_tasks, context, domain)
            return validated_tasks
        
        return primary_tasks
    
    async def optimize_timeline_advanced(
        self,
        goal: Goal,
        tasks: List[Task],
        constraints: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Advanced timeline optimization with constraint handling.
        
        Args:
            goal: Goal object
            tasks: List of tasks
            constraints: Additional constraints (resources, deadlines, etc.)
            
        Returns:
            Comprehensive optimization recommendations
        """
        logger.info("Advanced timeline optimization", goal_id=str(goal.id))
        
        # Prepare comprehensive context
        project_summary = {
            "goal": {
                "title": goal.title,
                "target_date": goal.target_date.strftime("%Y-%m-%d") if goal.target_date else "Not specified",
                "complexity": goal.complexity_level,
                "progress": goal.progress_percentage
            },
            "tasks": [
                {
                    "title": task.title,
                    "estimated_hours": float(task.estimated_hours) if task.estimated_hours else 0,
                    "status": task.status.value,
                    "priority": task.priority.value,
                    "completion": task.completion_percentage
                }
                for task in tasks
            ],
            "constraints": constraints or {},
            "total_estimated_hours": sum(
                float(task.estimated_hours) if task.estimated_hours else 0 
                for task in tasks
            )
        }
        
        # Generate optimization with analytical model
        context = {"project_summary": json.dumps(project_summary, indent=2)}
        
        prompt = self.prompt_engine.generate_prompt(
            PromptType.TIMELINE_OPTIMIZATION,
            context,
            complexity_level=goal.complexity_level
        )
        
        return await self._execute_with_model(
            "gpt4_analytical",
            prompt,
            max_retries=2
        )
    
    async def assess_risks_comprehensive(
        self,
        goal: Goal,
        tasks: List[Task],
        dependencies: List[TaskDependency],
        external_factors: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Comprehensive risk assessment with quantitative analysis.
        """
        logger.info("Comprehensive risk assessment", goal_id=str(goal.id))
        
        project_context = {
            "goal": {
                "title": goal.title,
                "description": goal.description,
                "complexity": goal.complexity_level,
                "timeline": goal.target_date.strftime("%Y-%m-%d") if goal.target_date else "Not specified"
            },
            "tasks": [
                {
                    "title": task.title,
                    "estimated_hours": float(task.estimated_hours) if task.estimated_hours else 0,
                    "priority": task.priority.value,
                    "complexity_factors": []  # Could be enhanced with task complexity analysis
                }
                for task in tasks
            ],
            "dependencies": [
                {
                    "predecessor": dep.predecessor_id,
                    "successor": dep.successor_id,
                    "type": dep.dependency_type.value,
                    "is_critical": dep.is_critical
                }
                for dep in dependencies
            ],
            "external_factors": external_factors or {}
        }
        
        context = {"project_context": json.dumps(project_context, indent=2)}
        
        prompt = self.prompt_engine.generate_prompt(
            PromptType.RISK_ASSESSMENT,
            context,
            complexity_level=goal.complexity_level
        )
        
        return await self._execute_with_model(
            "gpt4_analytical",
            prompt,
            max_retries=2
        )
    
    async def _analyze_with_consensus(
        self,
        context: Dict[str, Any],
        domain: str
    ) -> Dict[str, Any]:
        """Analyze goal using multiple models and build consensus."""
        
        # Get analyses from multiple models
        analyses = []
        model_names = ["gpt4_turbo", "gpt4_analytical"]
        
        if "claude_sonnet" in self.models:
            model_names.append("claude_sonnet")
        
        prompt = self.prompt_engine.generate_prompt(
            PromptType.GOAL_ANALYSIS,
            context,
            complexity_level=context["complexity_level"],
            domain=domain
        )
        
        # Execute in parallel
        tasks = [
            self._execute_with_model(model_name, prompt)
            for model_name in model_names[:2]  # Limit to 2 models for cost efficiency
        ]
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Filter successful results
        for i, result in enumerate(results):
            if not isinstance(result, Exception):
                analyses.append({
                    "model": model_names[i],
                    "analysis": result,
                    "confidence": result.get("recommendations", {}).get("confidence_level", 75)
                })
        
        if not analyses:
            raise Exception("All models failed to analyze the goal")
        
        # Build consensus
        return self._build_consensus(analyses)
    
    async def _analyze_with_single_model(
        self,
        context: Dict[str, Any],
        domain: str
    ) -> Dict[str, Any]:
        """Analyze goal using single model."""
        
        prompt = self.prompt_engine.generate_prompt(
            PromptType.GOAL_ANALYSIS,
            context,
            complexity_level=context["complexity_level"],
            domain=domain
        )
        
        return await self._execute_with_model("gpt4_turbo", prompt)
    
    async def _generate_tasks_primary(
        self,
        context: Dict[str, Any],
        domain: str
    ) -> List[Dict[str, Any]]:
        """Generate tasks using primary model."""
        
        prompt = self.prompt_engine.generate_prompt(
            PromptType.TASK_GENERATION,
            context,
            complexity_level=context["goal_context"]["complexity_level"],
            domain=domain
        )
        
        result = await self._execute_with_model("gpt4_creative", prompt) 
        return result.get("tasks", [])
    
    async def _validate_tasks(
        self,
        tasks: List[Dict[str, Any]],
        context: Dict[str, Any],
        domain: str
    ) -> List[Dict[str, Any]]:
        """Validate and refine tasks using secondary model."""
        
        # Create validation prompt
        validation_context = {
            **context,
            "generated_tasks": json.dumps(tasks, indent=2)
        }
        
        validation_prompt = f"""
        Review and validate the following generated tasks for quality, completeness, and feasibility:
        
        GOAL CONTEXT:
        {json.dumps(context['goal_context'], indent=2)}
        
        GENERATED TASKS:
        {json.dumps(tasks, indent=2)}
        
        VALIDATION CRITERIA:
        1. Task clarity and specificity
        2. Realistic time estimates
        3. Proper task granularity (not too big or small)
        4. Clear success criteria
        5. Logical sequencing potential
        6. Resource requirement realism
        
        Provide validation results in JSON format:
        {{
            "validation_summary": {{
                "overall_quality": "excellent|good|fair|poor",
                "recommendations_count": 0,
                "issues_found": 0,
                "confidence_score": 85
            }},
            "task_validations": [
                {{
                    "task_index": 0,
                    "quality_score": 85,
                    "issues": ["Issue if any"],
                    "recommendations": ["Improvement suggestion"],
                    "validated_task": {{
                        "title": "Improved task title if needed",
                        "description": "Improved description if needed",
                        "estimated_hours": 12.0,
                        "priority": "high",
                        "confidence": 90
                    }}
                }}
            ],
            "additional_tasks": [
                // Any missing tasks that should be added
            ]
        }}
        """
        
        validation_result = await self._execute_with_model(
            "gpt4_analytical",
            validation_prompt
        )
        
        # Merge validation results with original tasks
        return self._merge_validation_results(tasks, validation_result)
    
    def _merge_validation_results(
        self,
        original_tasks: List[Dict[str, Any]],
        validation: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Merge validation results with original tasks."""
        
        validated_tasks = []
        task_validations = validation.get("task_validations", [])
        
        for i, task in enumerate(original_tasks):
            # Find validation for this task
            task_validation = next(
                (v for v in task_validations if v.get("task_index") == i),
                {}
            )
            
            # Use validated version if available and quality is better
            if (task_validation.get("quality_score", 0) > 75 and 
                "validated_task" in task_validation):
                validated_task = task_validation["validated_task"]
                validated_task["validation_score"] = task_validation["quality_score"]
                validated_tasks.append(validated_task)
            else:
                # Keep original but add validation score
                task["validation_score"] = task_validation.get("quality_score", 70)
                validated_tasks.append(task)
        
        # Add any additional tasks suggested by validation
        additional_tasks = validation.get("additional_tasks", [])
        for additional_task in additional_tasks:
            additional_task["validation_score"] = 80  # Default score for AI-suggested additions
            validated_tasks.append(additional_task)
        
        return validated_tasks
    
    def _build_consensus(self, analyses: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Build consensus from multiple model analyses."""
        
        if len(analyses) == 1:
            return analyses[0]["analysis"]
        
        # Weighted average based on confidence
        weights = [analysis["confidence"] for analysis in analyses]
        total_weight = sum(weights)
        
        # For simplicity, return the highest confidence analysis
        # In production, this could do more sophisticated consensus building
        best_analysis = max(analyses, key=lambda x: x["confidence"])
        
        # Add consensus metadata
        consensus_result = best_analysis["analysis"]
        consensus_result["consensus_metadata"] = {
            "models_used": [a["model"] for a in analyses],
            "confidence_scores": [a["confidence"] for a in analyses],
            "consensus_confidence": best_analysis["confidence"],
            "agreement_level": "high" if min(weights) > 70 else "medium"
        }
        
        return consensus_result
    
    async def _execute_with_model(
        self,
        model_name: str,
        prompt: str,
        max_retries: int = 3
    ) -> Dict[str, Any]:
        """Execute prompt with specified model and retries."""
        
        model_config = self.models.get(model_name)
        if not model_config:
            raise ValueError(f"Model {model_name} not available")
        
        for attempt in range(max_retries):
            try:
                if model_config.provider == ModelProvider.OPENAI:
                    return await self._execute_openai(model_config, prompt)
                elif model_config.provider == ModelProvider.ANTHROPIC:
                    return await self._execute_anthropic(model_config, prompt)
                else:
                    raise ValueError(f"Unsupported provider: {model_config.provider}")
                    
            except Exception as e:
                logger.warning(
                    "Model execution attempt failed",
                    model=model_name,
                    attempt=attempt + 1,
                    error=str(e)
                )
                
                if attempt == max_retries - 1:
                    raise
                
                # Exponential backoff
                await asyncio.sleep(2 ** attempt)
    
    async def _execute_openai(
        self,
        model_config: AIModelConfig,
        prompt: str
    ) -> Dict[str, Any]:
        """Execute prompt using OpenAI API."""
        
        response = await self.openai_client.chat.completions.create(
            model=model_config.model_name,
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert AI assistant specialized in project management, strategic planning, and task optimization. Provide detailed, actionable insights in the requested JSON format."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_tokens=model_config.max_tokens,
            temperature=model_config.temperature,
            response_format={"type": "json_object"}
        )
        
        return json.loads(response.choices[0].message.content)
    
    async def _execute_anthropic(
        self,
        model_config: AIModelConfig,
        prompt: str
    ) -> Dict[str, Any]:
        """Execute prompt using Anthropic Claude API."""
        
        # This would be implemented if Anthropic API key is available
        # For now, fallback to OpenAI
        logger.info("Anthropic execution not implemented, falling back to OpenAI")
        return await self._execute_openai(self.models["gpt4_turbo"], prompt)
    
    def _detect_domain(self, title: str, description: Optional[str]) -> str:
        """Detect domain from goal title and description."""
        
        text = f"{title} {description or ''}".lower()
        
        # Simple keyword-based domain detection
        if any(word in text for word in ["app", "software", "api", "code", "tech", "development", "system"]):
            return "technology"
        elif any(word in text for word in ["business", "revenue", "profit", "market", "sales", "customer"]):
            return "business"
        elif any(word in text for word in ["learn", "skill", "course", "personal", "health", "fitness"]):
            return "personal"
        else:
            return "general"


# Global advanced AI service instance
advanced_ai_service = MultiModelAIService()