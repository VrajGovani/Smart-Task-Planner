/**
 * Core TypeScript type definitions for Smart Task Planner
 * 
 * Comprehensive type safety for all application entities
 * matching the backend API structure
 */

// ============================================================================
// ENUMS - Matching backend enums exactly
// ============================================================================

export enum Priority {
  LOW = 'low',
  MEDIUM = 'medium',
  HIGH = 'high',
  CRITICAL = 'critical'
}

export enum TaskStatus {
  NOT_STARTED = 'not_started',
  IN_PROGRESS = 'in_progress',
  COMPLETED = 'completed',
  BLOCKED = 'blocked'
}

export enum GoalStatus {
  NOT_STARTED = 'not_started',
  IN_PROGRESS = 'in_progress',
  COMPLETED = 'completed',
  ARCHIVED = 'archived'
}

export enum DependencyType {
  FINISH_TO_START = 'finish_to_start',
  START_TO_START = 'start_to_start',
  FINISH_TO_FINISH = 'finish_to_finish',
  START_TO_FINISH = 'start_to_finish'
}

// ============================================================================
// CORE ENTITIES - Matching backend models
// ============================================================================

export interface Goal {
  id: string;
  title: string;
  description: string;
  priority: Priority;
  status: GoalStatus;
  target_date?: string | null;
  created_at: string;
  updated_at: string;
  ai_analysis?: AIAnalysis | null;
}

export interface Task {
  id: string;
  goal_id: string;
  title: string;
  description: string;
  estimated_hours?: number | null;
  priority: Priority;
  status: TaskStatus;
  completion_percentage: number;
  due_date?: string | null;
  created_at: string;
  updated_at: string;
  ai_generated: boolean;
  ai_confidence?: number | null;
  category?: string | null;
  success_criteria?: string[] | null;
  deliverables?: string[] | null;
  notes?: string | null;
}

export interface TaskDependency {
  id: string;
  predecessor_id: string;
  successor_id: string;
  dependency_type: DependencyType;
  lag_days: number;
  is_critical: boolean;
  created_at: string;
}

// ============================================================================
// AI ANALYSIS TYPES - Advanced AI capabilities
// ============================================================================

export interface AIAnalysis {
  analysis_type: string;
  goal_analysis?: {
    feasibility: {
      score: number;
      level: string;
      success_probability: number;
      confidence_interval: [number, number];
    };
    resources: {
      estimated_hours: number;
      required_skills: string[];
      team_size: number;
      budget_estimate: Record<string, number>;
      critical_resources: string[];
    };
    timeline: {
      estimated_days: number;
      optimistic: number;
      pessimistic: number;
      milestones: Array<{
        name: string;
        day: number;
      }>;
    };
    risks: {
      level: string;
      identified_risks: Risk[];
      mitigation_strategies: MitigationStrategy[];
      contingencies: string[];
    };
    success_factors: {
      key_factors: string[];
      potential_blockers: string[];
      success_metrics: Metric[];
      kpis: KPI[];
    };
    quality: {
      scope_clarity: number;
      requirements_completeness: number;
      specificity: number;
      measurability: number;
    };
    recommendations: {
      optimization: string[];
      scope_adjustments: string[];
      implementation: string[];
      monitoring: string[];
    };
  };
  strategic_analysis?: {
    alignment: number;
    business_impact: string;
    roi_estimation: Record<string, number>;
    opportunity_cost: string;
  };
  benchmarks?: {
    similar_goals: Record<string, any>;
    industry_standards: Record<string, any>;
    best_practices: string[];
  };
  metadata: {
    ai_confidence: number;
    analysis_methods: string[];
    data_sources: string[];
    limitations: string[];
    analysis_timestamp: string;
  };
}

export interface Risk {
  category: string;
  description: string;
  probability: number;
  impact: string;
}

export interface MitigationStrategy {
  risk: string;
  strategy: string;
  effort: string;
}

export interface Metric {
  metric: string;
  target: string;
}

export interface KPI {
  kpi: string;
  frequency: string;
}

// ============================================================================
// TIMELINE OPTIMIZATION TYPES
// ============================================================================

export interface TimelineOptimization {
  algorithm: string;
  optimization_confidence: number;
  analysis_timestamp: string;
  results: {
    cmp_analysis?: CPMAnalysis;
    resource_optimization?: ResourceOptimization;
    monte_carlo_simulation?: MonteCarloResults;
    genetic_optimization?: GeneticOptimization;
    risk_analysis?: RiskAnalysis;
  };
  integrated_recommendations: Recommendation[];
  implementation_roadmap: ImplementationRoadmap;
}

export interface CPMAnalysis {
  algorithm: string;
  total_duration: number;
  critical_path: string[];
  critical_path_duration: number;
  critical_tasks: number;
  total_tasks: number;
  schedule_efficiency: number;
  task_details: Record<string, TaskScheduleDetails>;
}

export interface TaskScheduleDetails {
  earliest_start: number;
  earliest_finish: number;
  latest_start: number;
  latest_finish: number;
  total_float: number;
  free_float: number;
  is_critical: boolean;
}

export interface ResourceOptimization {
  algorithm: string;
  resource_conflicts: number;
  overallocation_periods: number;
  underutilization_periods: number;
  average_utilization: number;
  peak_utilization: number;
  utilization_variance: number;
  leveling_impact: {
    duration_increase: number;
    smoothness_improvement: number;
  };
  recommendations: string[];
}

export interface MonteCarloResults {
  algorithm: string;
  iterations: number;
  baseline_duration: number;
  simulation_results: {
    mean_duration: number;
    standard_deviation: number;
    min_duration: number;
    max_duration: number;
    percentiles: Record<string, number>;
  };
  uncertainty_analysis: {
    coefficient_of_variation: number;
    confidence_intervals: Record<string, [number, number]>;
  };
  critical_path_stability: {
    average_critical_tasks: number;
    critical_path_variance: number;
  };
  risk_assessment: {
    probability_on_time: number;
    expected_delay: number;
    risk_level: string;
  };
}

export interface GeneticOptimization {
  algorithm: string;
  objectives: string[];
  baseline_metrics: Record<string, any>;
  optimization_results: {
    pareto_solutions: number;
    best_duration_solution: OptimizationSolution;
    best_resource_solution: OptimizationSolution;
    balanced_solution: OptimizationSolution;
  };
  trade_off_analysis: Record<string, string>;
  recommendations: string[];
}

export interface OptimizationSolution {
  duration_improvement?: string;
  duration_increase?: string;
  resource_efficiency: string;
  quality_score: string;
}

export interface RiskAnalysis {
  algorithm: string;
  total_risks: number;
  risk_breakdown: {
    high_risks: number;
    medium_risks: number;
    low_risks: number;
  };
  risk_details: Risk[];
  overall_risk_level: string;
  mitigation_priorities: string[];
}

export interface Recommendation {
  priority: string;
  category: string;
  recommendation: string;
  impact: string;
  effort: string;
}

export interface ImplementationRoadmap {
  phase_1_immediate: RoadmapPhase;
  phase_2_optimization: RoadmapPhase;
  phase_3_monitoring: RoadmapPhase;
}

export interface RoadmapPhase {
  timeline: string;
  actions: string[];
  success_metrics: string[];
}

// ============================================================================
// PROGRESS INSIGHTS TYPES
// ============================================================================

export interface ProgressInsights {
  analysis_type: string;
  progress_metrics: {
    completion_percentage: number;
    completed_tasks: number;
    total_tasks: number;
    hours_completed: number;
    hours_remaining: number;
  };
  ai_insights?: any;
  insights?: {
    status: string;
    recommendations: string[];
  };
  confidence: number;
  analysis_timestamp: string;
}

// ============================================================================
// API RESPONSE TYPES
// ============================================================================

export interface APIResponse<T> {
  data: T;
  message?: string;
  success: boolean;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  size: number;
  pages: number;
}

export interface ErrorResponse {
  detail: string;
  error_code?: string;
  errors?: Record<string, string[]>;
}

// ============================================================================
// FORM TYPES - For React Hook Form
// ============================================================================

export interface CreateGoalForm {
  title: string;
  description: string;
  priority: Priority;
  target_date?: string;
}

export interface UpdateGoalForm extends Partial<CreateGoalForm> {
  status?: GoalStatus;
}

export interface CreateTaskForm {
  goal_id: string;
  title: string;
  description: string;
  estimated_hours?: number;
  priority: Priority;
  due_date?: string;
  category?: string;
  success_criteria?: string[];
  deliverables?: string[];
  notes?: string;
}

export interface UpdateTaskForm extends Partial<CreateTaskForm> {
  status?: TaskStatus;
  completion_percentage?: number;
}

// ============================================================================
// UI STATE TYPES
// ============================================================================

export interface UIState {
  sidebarOpen: boolean;
  theme: 'light' | 'dark';
  loading: boolean;
  notifications: Notification[];
}

export interface Notification {
  id: string;
  type: 'success' | 'error' | 'warning' | 'info';
  title: string;
  message?: string;
  duration?: number;
  timestamp: string;
}

// ============================================================================
// CHART/VISUALIZATION TYPES
// ============================================================================

export interface ChartDataPoint {
  name: string;
  value: number;
  color?: string;
}

export interface TimelineEvent {
  id: string;
  title: string;
  start: Date;
  end: Date;
  type: 'task' | 'milestone' | 'dependency';
  status: TaskStatus;
  priority: Priority;
  progress: number;
}

export interface GanttTask {
  id: string;
  name: string;
  start: Date;
  end: Date;
  progress: number;
  type: 'task' | 'milestone' | 'project';
  dependencies?: string[];
  isDisabled?: boolean;
  styles?: {
    backgroundColor?: string;
    backgroundSelectedColor?: string;
    progressColor?: string;
    progressSelectedColor?: string;
  };
}

// ============================================================================
// EXPORT TYPES
// ============================================================================

export interface ExportOptions {
  format: 'pdf' | 'excel' | 'csv';
  includeAnalysis: boolean;
  includeTimeline: boolean;
  includeRisks: boolean;
  dateRange?: {
    start: string;
    end: string;
  };
}

// ============================================================================
// FILTER AND SEARCH TYPES
// ============================================================================

export interface GoalFilters {
  status?: GoalStatus[];
  priority?: Priority[];
  dateRange?: {
    start: string;
    end: string;
  };
  search?: string;
}

export interface TaskFilters {
  status?: TaskStatus[];
  priority?: Priority[];
  goalId?: string;
  assignee?: string;
  dueDate?: {
    start: string;
    end: string;
  };
  search?: string;
}

// ============================================================================
// ANALYTICS TYPES
// ============================================================================

export interface Analytics {
  requests_processed: number;
  success_rate: number;
  average_response_time: number;
  model_performance: Record<string, any>;
  error_count: number;
  cache_hits: number;
  advanced_mode_enabled: boolean;
  uptime: string;
  last_updated: string;
}