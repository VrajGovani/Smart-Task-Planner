// Real API Service - Connected to Backend Database with Real-time AI
const API_BASE_URL = 'http://localhost:8002/api';

// TypeScript interfaces matching the backend
export interface Goal {
  id: string;
  title: string;
  description: string;
  category: 'personal' | 'career' | 'health' | 'education' | 'finance' | 'business';
  priority: 'low' | 'medium' | 'high' | 'critical';
  progress: number;
  status: 'active' | 'completed' | 'paused';
  due_date: string;
  ai_recommendations: string[];
  created_at: string;
  updated_at: string;
}

export interface Task {
  id: string;
  title: string;
  description: string;
  priority: 'low' | 'medium' | 'high' | 'critical';
  status: 'todo' | 'in_progress' | 'completed';
  due_date: string;
  goal_id?: string;
  created_at: string;
  updated_at: string;
}

export interface CreateGoalRequest {
  title: string;
  description?: string;
  category: string;
  priority: string;
  due_date: string;
}

export interface CreateTaskRequest {
  title: string;
  description?: string;
  priority: string;
  due_date: string;
  goal_id?: string;
}

// Real API Service Class
class RealApiService {
  private async makeRequest<T>(endpoint: string, options?: RequestInit): Promise<T> {
    try {
      const response = await fetch(`${API_BASE_URL}${endpoint}`, {
        headers: {
          'Content-Type': 'application/json',
          ...options?.headers,
        },
        ...options,
      });

      if (!response.ok) {
        throw new Error(`API Error: ${response.status} ${response.statusText}`);
      }

      return await response.json();
    } catch (error) {
      console.error(`API request failed for ${endpoint}:`, error);
      throw error;
    }
  }

  // Goals API
  async getGoals(): Promise<Goal[]> {
    console.log('🔄 Fetching goals from database...');
    const goals = await this.makeRequest<Goal[]>('/goals');
    console.log(`✅ Loaded ${goals.length} goals from database`);
    return goals;
  }

  async createGoal(goal: CreateGoalRequest): Promise<Goal> {
    console.log('🔄 Creating goal in database:', goal.title);
    const newGoal = await this.makeRequest<Goal>('/goals', {
      method: 'POST',
      body: JSON.stringify(goal),
    });
    console.log('✅ Goal saved to database:', newGoal.id);
    return newGoal;
  }

  async deleteGoal(id: string): Promise<void> {
    console.log('🔄 Deleting goal from database:', id);
    await this.makeRequest(`/goals/${id}`, {
      method: 'DELETE',
    });
    console.log('✅ Goal deleted from database');
  }

  async getAIRecommendations(goalId: string): Promise<{ recommendations: string[] }> {
    console.log('🤖 Getting AI recommendations for goal:', goalId);
    const result = await this.makeRequest<{ recommendations: string[] }>(`/goals/${goalId}/ai-recommendations`, {
      method: 'POST',
    });
    console.log('✅ AI recommendations generated:', result.recommendations.length);
    return result;
  }

  // Tasks API
  async getTasks(): Promise<Task[]> {
    console.log('🔄 Fetching tasks from database...');
    const tasks = await this.makeRequest<Task[]>('/tasks');
    console.log(`✅ Loaded ${tasks.length} tasks from database`);
    return tasks;
  }

  async createTask(task: CreateTaskRequest): Promise<Task> {
    console.log('🔄 Creating task in database:', task.title);
    const newTask = await this.makeRequest<Task>('/tasks', {
      method: 'POST',
      body: JSON.stringify(task),
    });
    console.log('✅ Task saved to database:', newTask.id);
    return newTask;
  }

  async updateTask(id: string, updates: Partial<Task>): Promise<void> {
    console.log('🔄 Updating task in database:', id, updates);
    await this.makeRequest(`/tasks/${id}?status=${updates.status}`, {
      method: 'PUT',
    });
    console.log('✅ Task updated in database');
  }

  async deleteTask(id: string): Promise<void> {
    console.log('🔄 Deleting task from database:', id);
    await this.makeRequest(`/tasks/${id}`, {
      method: 'DELETE',
    });
    console.log('✅ Task deleted from database');
  }
}

// Export the real API service
export const apiService = new RealApiService();

// React Hooks for Goals
import { useState, useEffect } from 'react';

export function useGoals() {
  const [goals, setGoals] = useState<Goal[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchGoals = async () => {
    try {
      setLoading(true);
      setError(null);
      const goalsData = await apiService.getGoals();
      setGoals(goalsData);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch goals');
      console.error('Error fetching goals:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchGoals();
  }, []);

  const createGoal = async (goalData: CreateGoalRequest) => {
    try {
      setError(null);
      const newGoal = await apiService.createGoal(goalData);
      setGoals(prev => [newGoal, ...prev]);
      return newGoal;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create goal');
      throw err;
    }
  };

  const updateGoal = async (id: string, updates: Partial<Goal>) => {
    try {
      setError(null);
      // For now, just update locally - you can add backend endpoint later
      setGoals(prev => prev.map(goal => 
        goal.id === id ? { ...goal, ...updates } : goal
      ));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update goal');
      throw err;
    }
  };

  const deleteGoal = async (id: string) => {
    try {
      setError(null);
      await apiService.deleteGoal(id);
      setGoals(prev => prev.filter(goal => goal.id !== id));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete goal');
      throw err;
    }
  };

  const getAIRecommendations = async (goalId: string) => {
    try {
      setError(null);
      const result = await apiService.getAIRecommendations(goalId);
      
      // Update the goal with AI recommendations
      setGoals(prev => prev.map(goal => 
        goal.id === goalId 
          ? { ...goal, ai_recommendations: result.recommendations }
          : goal
      ));
      
      return result;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to get AI recommendations');
      throw err;
    }
  };

  return {
    goals,
    loading,
    error,
    createGoal,
    updateGoal,
    deleteGoal,
    getAIRecommendations,
    refetch: fetchGoals
  };
}

// React Hooks for Tasks
export function useTasks() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      setError(null);
      const tasksData = await apiService.getTasks();
      setTasks(tasksData);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch tasks');
      console.error('Error fetching tasks:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTasks();
  }, []);

  const createTask = async (taskData: CreateTaskRequest) => {
    try {
      setError(null);
      const newTask = await apiService.createTask(taskData);
      setTasks(prev => [newTask, ...prev]);
      return newTask;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create task');
      throw err;
    }
  };

  const updateTask = async (id: string, updates: Partial<Task>) => {
    try {
      setError(null);
      await apiService.updateTask(id, updates);
      setTasks(prev => prev.map(task => 
        task.id === id ? { ...task, ...updates } : task
      ));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update task');
      throw err;
    }
  };

  const deleteTask = async (id: string) => {
    try {
      setError(null);
      await apiService.deleteTask(id);
      setTasks(prev => prev.filter(task => task.id !== id));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete task');
      throw err;
    }
  };

  return {
    tasks,
    loading,
    error,
    createTask,
    updateTask,
    deleteTask,
    refetch: fetchTasks
  };
}