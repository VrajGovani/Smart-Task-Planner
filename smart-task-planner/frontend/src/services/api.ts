/**
 * API Service Layer
 * 
 * Centralized HTTP client for communicating with the FastAPI backend
 * Includes comprehensive error handling, request/response interceptors,
 * and type-safe API calls
 */

import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse, AxiosError } from 'axios';
import type { 
  Goal, 
  Task, 
  TaskDependency,
  AIAnalysis,
  TimelineOptimization,
  ProgressInsights,
  Analytics,
  PaginatedResponse,
  ErrorResponse,
  CreateGoalForm,
  UpdateGoalForm,
  CreateTaskForm,
  UpdateTaskForm,
  GoalFilters,
  TaskFilters,
  ExportOptions
} from '../types/index';

// ============================================================================
// API CONFIGURATION
// ============================================================================

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';
const API_TIMEOUT = 30000; // 30 seconds

// ============================================================================
// AXIOS INSTANCE CONFIGURATION
// ============================================================================

class APIClient {
  private client: AxiosInstance;
  private requestQueue: Map<string, AbortController> = new Map();

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      timeout: API_TIMEOUT,
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
      },
    });

    this.setupInterceptors();
  }

  private setupInterceptors() {
    // Request interceptor
    this.client.interceptors.request.use(
      (config: any) => {
        // Add timestamp for request tracking
        config.metadata = { startTime: new Date() };
        
        // Add request ID for deduplication
        const requestId = this.generateRequestId(config);
        config.headers['X-Request-ID'] = requestId;
        
        // Add auth token if available
        const token = localStorage.getItem('auth_token');
        if (token) {
          config.headers['Authorization'] = `Bearer ${token}`;
        }
        
        console.log(`[API] ${config.method?.toUpperCase()} ${config.url}`, {
          params: config.params,
          data: config.data
        });
        
        return config;
      },
      (error: any) => {
        console.error('[API] Request error:', error);
        return Promise.reject(error);
      }
    );

    // Response interceptor
    this.client.interceptors.response.use(
      (response: AxiosResponse) => {
        const duration = (response.config as any).metadata?.startTime 
          ? new Date().getTime() - (response.config as any).metadata.startTime.getTime()
          : 0;
        console.log(`[API] ${response.status} ${response.config.method?.toUpperCase()} ${response.config.url} (${duration}ms)`);
        
        return response;
      },
      (error: AxiosError<ErrorResponse>) => {
        const duration = (error.config as any)?.metadata?.startTime 
          ? new Date().getTime() - (error.config as any).metadata.startTime.getTime()
          : 0;
          
        console.error(`[API] ${error.response?.status || 'ERROR'} ${error.config?.method?.toUpperCase()} ${error.config?.url} (${duration}ms)`, {
          status: error.response?.status,
          data: error.response?.data,
          message: error.message
        });

        // Handle different error types
        if (error.response?.status === 401) {
          // Handle authentication errors
          this.handleAuthError();
        } else if (error.response?.status === 429) {
          // Handle rate limiting
          console.warn('[API] Rate limit exceeded, consider implementing retry logic');
        }

        return Promise.reject(this.transformError(error));
      }
    );
  }

  private generateRequestId(config: AxiosRequestConfig): string {
    const method = config.method?.toUpperCase() || 'GET';
    const url = config.url || '';
    const params = JSON.stringify(config.params || {});
    const data = JSON.stringify(config.data || {});
    
    return btoa(`${method}:${url}:${params}:${data}`).slice(0, 16);
  }

  private handleAuthError() {
    // Clear auth token and redirect to login
    localStorage.removeItem('auth_token');
    // Could dispatch a logout action here if using Redux/Zustand
    window.location.href = '/login';
  }

  private transformError(error: AxiosError<ErrorResponse>): Error {
    const message = error.response?.data?.detail || error.message || 'Unknown error occurred';
    const transformedError = new Error(message);
    
    // Add additional error properties
    (transformedError as any).status = error.response?.status;
    (transformedError as any).code = error.response?.data?.error_code;
    (transformedError as any).errors = error.response?.data?.errors;
    
    return transformedError;
  }

  // Generic request method with full type safety
  private async request<T>(config: AxiosRequestConfig): Promise<T> {
    try {
      const response = await this.client.request<T>(config);
      return response.data;
    } catch (error) {
      throw error;
    }
  }

  // Cancel ongoing requests
  public cancelRequest(requestId: string) {
    const controller = this.requestQueue.get(requestId);
    if (controller) {
      controller.abort();
      this.requestQueue.delete(requestId);
    }
  }

  public cancelAllRequests() {
    this.requestQueue.forEach((controller) => controller.abort());
    this.requestQueue.clear();
  }

  // ============================================================================
  // GOALS API
  // ============================================================================

  async getGoals(filters?: GoalFilters): Promise<PaginatedResponse<Goal>> {
    return this.request<PaginatedResponse<Goal>>({
      method: 'GET',
      url: '/api/v1/goals/',
      params: filters,
    });
  }

  async getGoal(id: string): Promise<Goal> {
    return this.request<Goal>({
      method: 'GET',
      url: `/api/v1/goals/${id}`,
    });
  }

  async createGoal(data: CreateGoalForm): Promise<Goal> {
    return this.request<Goal>({
      method: 'POST',
      url: '/api/v1/goals/',
      data,
    });
  }

  async updateGoal(id: string, data: UpdateGoalForm): Promise<Goal> {
    return this.request<Goal>({
      method: 'PUT',
      url: `/api/v1/goals/${id}`,
      data,
    });
  }

  async deleteGoal(id: string): Promise<void> {
    return this.request<void>({
      method: 'DELETE',
      url: `/api/v1/goals/${id}`,
    });
  }

  async getGoalProgress(id: string): Promise<{ completion_percentage: number; total_tasks: number; completed_tasks: number; }> {
    return this.request({
      method: 'GET',
      url: `/api/v1/goals/${id}/progress`,
    });
  }

  // ============================================================================
  // TASKS API
  // ============================================================================

  async getTasks(filters?: TaskFilters): Promise<PaginatedResponse<Task>> {
    return this.request<PaginatedResponse<Task>>({
      method: 'GET',
      url: '/api/v1/tasks/',
      params: filters,
    });
  }

  async getTask(id: string): Promise<Task> {
    return this.request<Task>({
      method: 'GET',
      url: `/api/v1/tasks/${id}`,
    });
  }

  async getGoalTasks(goalId: string): Promise<Task[]> {
    return this.request<Task[]>({
      method: 'GET',
      url: `/api/v1/goals/${goalId}/tasks`,
    });
  }

  async createTask(data: CreateTaskForm): Promise<Task> {
    return this.request<Task>({
      method: 'POST',
      url: '/api/v1/tasks/',
      data,
    });
  }

  async updateTask(id: string, data: UpdateTaskForm): Promise<Task> {
    return this.request<Task>({
      method: 'PUT',
      url: `/api/v1/tasks/${id}`,
      data,
    });
  }

  async updateTaskStatus(id: string, status: string, completion_percentage?: number): Promise<Task> {
    return this.request<Task>({
      method: 'PUT',
      url: `/api/v1/tasks/${id}/status`,
      data: { status, completion_percentage },
    });
  }

  async deleteTask(id: string): Promise<void> {
    return this.request<void>({
      method: 'DELETE',
      url: `/api/v1/tasks/${id}`,
    });
  }

  // ============================================================================
  // TASK DEPENDENCIES API
  // ============================================================================

  async getTaskDependencies(taskId: string): Promise<TaskDependency[]> {
    return this.request<TaskDependency[]>({
      method: 'GET',
      url: `/api/v1/tasks/${taskId}/dependencies`,
    });
  }

  async createTaskDependency(data: Omit<TaskDependency, 'id' | 'created_at'>): Promise<TaskDependency> {
    return this.request<TaskDependency>({
      method: 'POST',
      url: `/api/v1/tasks/${data.successor_id}/dependencies`,
      data,
    });
  }

  async deleteTaskDependency(id: string): Promise<void> {
    return this.request<void>({
      method: 'DELETE',
      url: `/api/v1/task-dependencies/${id}`,
    });
  }

  // ============================================================================
  // AI SERVICES API - World-Class AI Features
  // ============================================================================

  async analyzeGoal(goalId: string, regenerate: boolean = false): Promise<{ goal_id: string; analysis: AIAnalysis; status: string; }> {
    return this.request({
      method: 'POST',
      url: '/api/v1/ai/analyze-goal',
      data: { goal_id: goalId, regenerate },
    });
  }

  async analyzeGoalComprehensive(
    goalId: string, 
    analysisDepth: 'quick' | 'standard' | 'deep' | 'strategic' = 'standard',
    regenerate: boolean = false
  ): Promise<{
    goal_id: string;
    analysis: AIAnalysis;
    cached: boolean;
    analysis_depth: string;
    status: string;
  }> {
    return this.request({
      method: 'POST',
      url: `/api/v1/ai/analyze-goal-comprehensive/${goalId}`,
      params: { analysis_depth: analysisDepth, regenerate },
    });
  }

  async generateTasks(goalId: string, regenerate: boolean = false): Promise<{ goal_id: string; tasks: Task[]; status: string; }> {
    return this.request({
      method: 'POST',
      url: `/api/v1/ai/generate-tasks/${goalId}`,
      params: { regenerate },
    });
  }

  async optimizeTimelineAdvanced(
    goalId: string, 
    objectives: string[] = ['minimize_duration', 'balance_resources']
  ): Promise<{
    goal_id: string;
    optimization: TimelineOptimization;
    status: string;
    objectives_used: string[];
  }> {
    return this.request({
      method: 'POST',
      url: `/api/v1/ai/optimize-timeline-advanced/${goalId}`,
      data: { objectives },
    });
  }

  async getProgressInsightsAdvanced(
    goalId: string, 
    includePredictions: boolean = true
  ): Promise<{
    goal_id: string;
    insights: ProgressInsights;
    generated_at: string;
    confidence: number;
  }> {
    return this.request({
      method: 'GET',
      url: `/api/v1/ai/progress-insights-advanced/${goalId}`,
      params: { include_predictions: includePredictions },
    });
  }

  async getRiskAssessmentComprehensive(
    goalId: string, 
    includeMitigation: boolean = true
  ): Promise<{
    goal_id: string;
    risk_assessment: any;
    include_mitigation: boolean;
    status: string;
  }> {
    return this.request({
      method: 'POST',
      url: `/api/v1/ai/risk-assessment-comprehensive/${goalId}`,
      data: { include_mitigation: includeMitigation },
    });
  }

  async getAIAnalytics(): Promise<{
    analytics: Analytics;
    service_status: string;
    advanced_features_enabled: boolean;
    recommendations: string[];
  }> {
    return this.request({
      method: 'GET',
      url: '/api/v1/ai/ai-analytics',
    });
  }

  // ============================================================================
  // EXPORT API
  // ============================================================================

  async exportGoalPDF(goalId: string, options?: ExportOptions): Promise<Blob> {
    const response = await this.client.request({
      method: 'GET',
      url: `/api/v1/export/goals/${goalId}/pdf`,
      params: options,
      responseType: 'blob',
    });
    return response.data;
  }

  async exportGoalExcel(goalId: string, options?: ExportOptions): Promise<Blob> {
    const response = await this.client.request({
      method: 'GET',
      url: `/api/v1/export/goals/${goalId}/excel`,
      params: options,
      responseType: 'blob',
    });
    return response.data;
  }

  // ============================================================================
  // UTILITY METHODS
  // ============================================================================

  async healthCheck(): Promise<{ status: string; timestamp: string; version: string; }> {
    return this.request({
      method: 'GET',
      url: '/health',
    });
  }

  async getOpenAPISpec(): Promise<any> {
    return this.request({
      method: 'GET',
      url: '/openapi.json',
    });
  }
}

// ============================================================================
// SINGLETON INSTANCE
// ============================================================================

export const apiClient = new APIClient();

// ============================================================================
// CONVENIENCE EXPORTS
// ============================================================================

export const {
  getGoals,
  getGoal,
  createGoal,
  updateGoal,
  deleteGoal,
  getGoalProgress,
  getTasks,
  getTask,
  getGoalTasks,
  createTask,
  updateTask,
  updateTaskStatus,
  deleteTask,
  getTaskDependencies,
  createTaskDependency,
  deleteTaskDependency,
  analyzeGoal,
  analyzeGoalComprehensive,
  generateTasks,
  optimizeTimelineAdvanced,
  getProgressInsightsAdvanced,
  getRiskAssessmentComprehensive,
  getAIAnalytics,
  exportGoalPDF,
  exportGoalExcel,
  healthCheck,
  getOpenAPISpec,
  cancelRequest: cancelAPIRequest,
  cancelAllRequests: cancelAllAPIRequests,
} = apiClient;

export default apiClient;