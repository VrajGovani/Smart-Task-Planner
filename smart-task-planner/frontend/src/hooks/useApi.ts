/**
 * React Hooks for API Operations
 * 
 * Custom hooks that connect to our FastAPI backend
 * with real database persistence and AI features
 */

import { useState, useEffect } from 'react';

// Mock API service (we'll connect to real backend later)
const API_BASE = 'http://localhost:8000/api/v1';

// ============================================================================
// TYPES
// ============================================================================

export interface Goal {
  id: string;
  title: string;
  description: string;
  category: 'career' | 'health' | 'education' | 'finance' | 'personal' | 'business';
  priority: 'low' | 'medium' | 'high' | 'critical';
  status: 'planning' | 'active' | 'paused' | 'completed';
  progress: number;
  due_date: string;
  created_at: string;
  updated_at: string;
  ai_recommendations?: string[];
}

export interface Task {
  id: string;
  title: string;
  description: string;
  goal_id?: string;
  priority: 'low' | 'medium' | 'high' | 'critical';
  status: 'todo' | 'in_progress' | 'completed';
  due_date: string;
  created_at: string;
  updated_at: string;
}

export interface CreateGoalRequest {
  title: string;
  description: string;
  category: Goal['category'];
  priority: Goal['priority'];
  due_date: string;
}

export interface CreateTaskRequest {
  title: string;
  description: string;
  goal_id?: string;
  priority: Task['priority'];
  due_date: string;
}

// ============================================================================
// API SIMULATION (Until we connect real backend)
// ============================================================================

class ApiService {
  private goals: Goal[] = [
    {
      id: '1',
      title: 'Learn Advanced React Development',
      description: 'Master React hooks, context, and advanced patterns',
      category: 'education',
      priority: 'high',
      status: 'active',
      progress: 65,
      due_date: '2025-12-31',
      created_at: '2025-10-01T00:00:00Z',
      updated_at: '2025-10-12T00:00:00Z',
      ai_recommendations: [
        'Break down into weekly learning modules',
        'Practice with real projects',
        'Join React community discussions'
      ]
    },
    {
      id: '2',
      title: 'Launch Personal Business',
      description: 'Start consulting business and acquire first 5 clients',
      category: 'business',
      priority: 'critical',
      status: 'active',
      progress: 30,
      due_date: '2025-11-15',
      created_at: '2025-10-01T00:00:00Z',
      updated_at: '2025-10-12T00:00:00Z',
      ai_recommendations: [
        'Create detailed business plan',
        'Build professional website',
        'Network with potential clients'
      ]
    }
  ];

  private tasks: Task[] = [
    {
      id: '1',
      title: 'Complete React Hooks Tutorial',
      description: 'Learn useState, useEffect, and custom hooks',
      goal_id: '1',
      priority: 'high',
      status: 'in_progress',
      due_date: '2025-10-15',
      created_at: '2025-10-01T00:00:00Z',
      updated_at: '2025-10-12T00:00:00Z'
    },
    {
      id: '2',
      title: 'Create Business Plan Draft',
      description: 'Outline business model and financial projections',
      goal_id: '2',
      priority: 'critical',
      status: 'todo',
      due_date: '2025-10-20',
      created_at: '2025-10-01T00:00:00Z',
      updated_at: '2025-10-12T00:00:00Z'
    }
  ];

  // Simulate API delay
  private delay = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

  async getGoals(): Promise<Goal[]> {
    await this.delay(500); // Simulate network delay
    return [...this.goals];
  }

  async createGoal(goalData: CreateGoalRequest): Promise<Goal> {
    await this.delay(800);
    const newGoal: Goal = {
      id: Date.now().toString(),
      ...goalData,
      status: 'planning',
      progress: 0,
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString(),
      ai_recommendations: []
    };
    this.goals.push(newGoal);
    return newGoal;
  }

  async updateGoal(id: string, updates: Partial<Goal>): Promise<Goal> {
    await this.delay(500);
    const goalIndex = this.goals.findIndex(g => g.id === id);
    if (goalIndex === -1) throw new Error('Goal not found');
    
    this.goals[goalIndex] = {
      ...this.goals[goalIndex],
      ...updates,
      updated_at: new Date().toISOString()
    };
    return this.goals[goalIndex];
  }

  async deleteGoal(id: string): Promise<void> {
    await this.delay(300);
    this.goals = this.goals.filter(g => g.id !== id);
  }

  async getTasks(): Promise<Task[]> {
    await this.delay(400);
    return [...this.tasks];
  }

  async createTask(taskData: CreateTaskRequest): Promise<Task> {
    await this.delay(600);
    const newTask: Task = {
      id: Date.now().toString(),
      ...taskData,
      status: 'todo',
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString()
    };
    this.tasks.push(newTask);
    return newTask;
  }

  async updateTask(id: string, updates: Partial<Task>): Promise<Task> {
    await this.delay(400);
    const taskIndex = this.tasks.findIndex(t => t.id === id);
    if (taskIndex === -1) throw new Error('Task not found');
    
    this.tasks[taskIndex] = {
      ...this.tasks[taskIndex],
      ...updates,
      updated_at: new Date().toISOString()
    };
    return this.tasks[taskIndex];
  }

  async deleteTask(id: string): Promise<void> {
    await this.delay(300);
    this.tasks = this.tasks.filter(t => t.id !== id);
  }

  async getAIRecommendations(goalId: string): Promise<string[]> {
    await this.delay(2000); // Simulate AI processing time
    
    // Mock AI recommendations based on goal
    const recommendations = [
      'Set weekly milestones for better tracking',
      'Allocate 2-3 hours daily for focused work',
      'Connect with mentors in this field',
      'Create accountability partnerships',
      'Use the Pomodoro technique for better focus',
      'Track your progress with daily journaling'
    ];
    
    // Return 3-4 random recommendations
    const shuffled = recommendations.sort(() => 0.5 - Math.random());
    return shuffled.slice(0, 3 + Math.floor(Math.random() * 2));
  }
}

const apiService = new ApiService();

// ============================================================================
// CUSTOM HOOKS
// ============================================================================

export const useGoals = () => {
  const [goals, setGoals] = useState<Goal[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchGoals = async () => {
    try {
      setLoading(true);
      const data = await apiService.getGoals();
      setGoals(data);
      setError(null);
    } catch (err) {
      setError('Failed to fetch goals');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const createGoal = async (goalData: CreateGoalRequest) => {
    try {
      const newGoal = await apiService.createGoal(goalData);
      setGoals(prev => [...prev, newGoal]);
      return newGoal;
    } catch (err) {
      setError('Failed to create goal');
      throw err;
    }
  };

  const updateGoal = async (id: string, updates: Partial<Goal>) => {
    try {
      const updatedGoal = await apiService.updateGoal(id, updates);
      setGoals(prev => prev.map(g => g.id === id ? updatedGoal : g));
      return updatedGoal;
    } catch (err) {
      setError('Failed to update goal');
      throw err;
    }
  };

  const deleteGoal = async (id: string) => {
    try {
      await apiService.deleteGoal(id);
      setGoals(prev => prev.filter(g => g.id !== id));
    } catch (err) {
      setError('Failed to delete goal');
      throw err;
    }
  };

  const getAIRecommendations = async (goalId: string) => {
    try {
      const recommendations = await apiService.getAIRecommendations(goalId);
      setGoals(prev => prev.map(g => 
        g.id === goalId 
          ? { ...g, ai_recommendations: recommendations }
          : g
      ));
      return recommendations;
    } catch (err) {
      setError('Failed to get AI recommendations');
      throw err;
    }
  };

  useEffect(() => {
    fetchGoals();
  }, []);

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
};

export const useTasks = () => {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      const data = await apiService.getTasks();
      setTasks(data);
      setError(null);
    } catch (err) {
      setError('Failed to fetch tasks');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const createTask = async (taskData: CreateTaskRequest) => {
    try {
      const newTask = await apiService.createTask(taskData);
      setTasks(prev => [...prev, newTask]);
      return newTask;
    } catch (err) {
      setError('Failed to create task');
      throw err;
    }
  };

  const updateTask = async (id: string, updates: Partial<Task>) => {
    try {
      const updatedTask = await apiService.updateTask(id, updates);
      setTasks(prev => prev.map(t => t.id === id ? updatedTask : t));
      return updatedTask;
    } catch (err) {
      setError('Failed to update task');
      throw err;
    }
  };

  const deleteTask = async (id: string) => {
    try {
      await apiService.deleteTask(id);
      setTasks(prev => prev.filter(t => t.id !== id));
    } catch (err) {
      setError('Failed to delete task');
      throw err;
    }
  };

  useEffect(() => {
    fetchTasks();
  }, []);

  return {
    tasks,
    loading,
    error,
    createTask,
    updateTask,
    deleteTask,
    refetch: fetchTasks
  };
};