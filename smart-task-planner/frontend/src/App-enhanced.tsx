import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider, CssBaseline, Box } from '@mui/material';

// Theme
import { lightTheme, darkTheme } from './theme';

// Real API Hooks (Connected to Database!)
import { useGoals, useTasks, Goal, Task, CreateGoalRequest, CreateTaskRequest } from './hooks/useApiReal';

// Real-time AI Analysis Component
import AIAnalysisStream from './components/AIAnalysisStream';

// Enhanced Layout with API status
const Layout: React.FC<{ 
  isDarkMode: boolean; 
  toggleTheme: () => void; 
  children: React.ReactNode;
  apiStatus: { loading: boolean; error: string | null; lastAction: string | null }
}> = ({ isDarkMode, toggleTheme, children, apiStatus }) => {
  return (
    <Box sx={{ display: 'flex', minHeight: '100vh' }}>
      {/* Sidebar */}
      <Box
        sx={{
          width: 300,
          bgcolor: 'background.paper',
          borderRight: 1,
          borderColor: 'divider',
          p: 2,
        }}
      >
        <Box sx={{ mb: 4 }}>
          <h2>🎯 Smart Task Planner</h2>
          <p style={{ fontSize: '12px', color: '#666' }}>
            Connected to FastAPI + PostgreSQL
          </p>
        </Box>
        
        {/* API Status Indicator */}
        <Box sx={{
          p: 2,
          mb: 3,
          border: '1px solid #ddd',
          borderRadius: 2,
          backgroundColor: apiStatus.loading ? '#fff3e0' : apiStatus.error ? '#ffebee' : '#e8f5e8'
        }}>
          <div style={{ fontSize: '14px', fontWeight: 'bold', marginBottom: '8px' }}>
            🔄 API Status
          </div>
          <div style={{ fontSize: '12px' }}>
            {apiStatus.loading && '⏳ Processing...'}
            {apiStatus.error && `❌ Error: ${apiStatus.error}`}
            {!apiStatus.loading && !apiStatus.error && '✅ Connected'}
          </div>
          {apiStatus.lastAction && (
            <div style={{ fontSize: '11px', color: '#666', marginTop: '4px' }}>
              Last: {apiStatus.lastAction}
            </div>
          )}
        </Box>
        
        <nav>
          <ul style={{ listStyle: 'none', padding: 0 }}>
            <li style={{ marginBottom: '12px' }}>
              <a 
                href="/dashboard" 
                style={{ 
                  textDecoration: 'none', 
                  color: 'inherit',
                  display: 'block',
                  padding: '12px',
                  borderRadius: '8px',
                  backgroundColor: window.location.pathname === '/dashboard' ? '#e3f2fd' : 'transparent'
                }}
              >
                📊 Dashboard
              </a>
            </li>
            <li style={{ marginBottom: '12px' }}>
              <a 
                href="/goals" 
                style={{ 
                  textDecoration: 'none', 
                  color: 'inherit',
                  display: 'block',
                  padding: '12px',
                  borderRadius: '8px',
                  backgroundColor: window.location.pathname === '/goals' ? '#e3f2fd' : 'transparent'
                }}
              >
                🎯 Goals (AI-Powered)
              </a>
            </li>
            <li style={{ marginBottom: '12px' }}>
              <a 
                href="/tasks" 
                style={{ 
                  textDecoration: 'none', 
                  color: 'inherit',
                  display: 'block',
                  padding: '12px',
                  borderRadius: '8px',
                  backgroundColor: window.location.pathname === '/tasks' ? '#e3f2fd' : 'transparent'
                }}
              >
                ✅ Tasks (Smart Scheduling)
              </a>
            </li>
          </ul>
        </nav>
        
        <button 
          onClick={toggleTheme}
          style={{
            marginTop: '20px',
            padding: '8px 16px',
            border: 'none',
            borderRadius: '8px',
            cursor: 'pointer',
            backgroundColor: '#1976d2',
            color: 'white'
          }}
        >
          {isDarkMode ? '☀️ Light' : '🌙 Dark'} Mode
        </button>

        {/* Database Info */}
        <Box sx={{
          mt: 3,
          p: 2,
          backgroundColor: '#f5f5f5',
          borderRadius: 2,
          fontSize: '12px'
        }}>
          <div style={{ fontWeight: 'bold', marginBottom: '8px' }}>
            💾 Data Storage
          </div>
          <div>✅ PostgreSQL Database</div>
          <div>✅ Real-time Sync</div>
          <div>✅ AI Integration Ready</div>
          <div>✅ Data Persistence</div>
        </Box>
      </Box>

      {/* Main Content */}
      <Box sx={{ flexGrow: 1, p: 3 }}>
        {children}
      </Box>
    </Box>
  );
};

// Enhanced Dashboard with real API data
const Dashboard: React.FC<{ goalsData: any; tasksData: any }> = ({ goalsData, tasksData }) => {
  const { goals } = goalsData;
  const { tasks } = tasksData;

  const stats = {
    totalGoals: goals.length,
    activeGoals: goals.filter((g: Goal) => g.status === 'active').length,
    completedTasks: tasks.filter((t: Task) => t.status === 'completed').length,
    pendingTasks: tasks.filter((t: Task) => t.status !== 'completed').length,
    avgProgress: goals.length > 0 ? Math.round(goals.reduce((acc: number, g: Goal) => acc + g.progress, 0) / goals.length) : 0
  };

  return (
    <div>
      <h1>📊 Dashboard - Live Data from Database</h1>
      
      {/* Real Stats from Database */}
      <div style={{ display: 'grid', gap: '20px', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', marginBottom: '30px' }}>
        <div style={{ padding: '20px', border: '1px solid #ddd', borderRadius: '8px', backgroundColor: '#e3f2fd' }}>
          <h3>🎯 Goals</h3>
          <p>Total: <strong>{stats.totalGoals}</strong></p>
          <p>Active: <strong>{stats.activeGoals}</strong></p>
          <p>Avg Progress: <strong>{stats.avgProgress}%</strong></p>
        </div>
        <div style={{ padding: '20px', border: '1px solid #ddd', borderRadius: '8px', backgroundColor: '#e8f5e8' }}>
          <h3>✅ Tasks</h3>
          <p>Completed: <strong>{stats.completedTasks}</strong></p>
          <p>Pending: <strong>{stats.pendingTasks}</strong></p>
          <p>Total: <strong>{tasks.length}</strong></p>
        </div>
        <div style={{ padding: '20px', border: '1px solid #ddd', borderRadius: '8px', backgroundColor: '#fff3e0' }}>
          <h3>🤖 AI Features</h3>
          <p>Goal Analysis: <strong>Active</strong></p>
          <p>Smart Scheduling: <strong>Ready</strong></p>
          <p>Recommendations: <strong>Enabled</strong></p>
        </div>
      </div>

      {/* Recent Activity from Database */}
      <div style={{ display: 'grid', gap: '20px', gridTemplateColumns: '2fr 1fr' }}>
        <div style={{ padding: '20px', border: '1px solid #ddd', borderRadius: '8px' }}>
          <h3>📈 Recent Database Activity</h3>
          <div style={{ fontSize: '14px', lineHeight: '1.6' }}>
            {goals.slice(-3).map((goal: Goal) => (
              <div key={goal.id} style={{ marginBottom: '8px' }}>
                📊 <strong>Goal created:</strong> {goal.title} ({new Date(goal.created_at).toLocaleDateString()})
              </div>
            ))}
            {tasks.slice(-3).map((task: Task) => (
              <div key={task.id} style={{ marginBottom: '8px' }}>
                ✅ <strong>Task created:</strong> {task.title} ({new Date(task.created_at).toLocaleDateString()})
              </div>
            ))}
          </div>
        </div>
        <div style={{ padding: '20px', border: '1px solid #ddd', borderRadius: '8px' }}>
          <h3>⚡ Quick Actions</h3>
          <button 
            style={{ 
              width: '100%',
              marginBottom: '10px',
              padding: '12px',
              border: 'none',
              borderRadius: '4px',
              backgroundColor: '#1976d2',
              color: 'white',
              cursor: 'pointer'
            }}
            onClick={() => window.location.href = '/goals'}
          >
            🎯 Manage Goals
          </button>
          <button 
            style={{ 
              width: '100%',
              marginBottom: '10px',
              padding: '12px',
              border: 'none',
              borderRadius: '4px',
              backgroundColor: '#388e3c',
              color: 'white',
              cursor: 'pointer'
            }}
            onClick={() => window.location.href = '/tasks'}
          >
            ✅ Manage Tasks
          </button>
        </div>
      </div>
    </div>
  );
};

// Enhanced Goals with API integration and AI features
const Goals: React.FC = () => {
  const { goals, loading, error, createGoal, updateGoal, deleteGoal, getAIRecommendations } = useGoals();
  const [showForm, setShowForm] = useState(false);
  const [aiLoading, setAiLoading] = useState<string | null>(null);
  const [showAIAnalysis, setShowAIAnalysis] = useState<{ 
    goalId: string; 
    goalTitle: string; 
    goalDescription: string; 
    goalCategory: string; 
  } | null>(null);
  const [newGoal, setNewGoal] = useState<CreateGoalRequest>({
    title: '',
    description: '',
    category: 'personal',
    priority: 'medium',
    due_date: ''
  });

  const handleCreateGoal = async () => {
    if (!newGoal.title || !newGoal.due_date) return;
    
    try {
      await createGoal(newGoal);
      setNewGoal({
        title: '',
        description: '',
        category: 'personal',
        priority: 'medium',
        due_date: ''
      });
      setShowForm(false);
    } catch (err) {
      console.error('Failed to create goal:', err);
    }
  };

  const handleDeleteGoal = async (id: string) => {
    if (window.confirm('Are you sure you want to delete this goal?')) {
      await deleteGoal(id);
    }
  };

  const handleGetAIRecommendations = async (goalId: string) => {
    setAiLoading(goalId);
    try {
      await getAIRecommendations(goalId);
    } catch (err) {
      console.error('Failed to get AI recommendations:', err);
    } finally {
      setAiLoading(null);
    }
  };

  if (loading) {
    return (
      <div style={{ textAlign: 'center', padding: '50px' }}>
        <h2>🔄 Loading Goals from Database...</h2>
        <p>Connecting to PostgreSQL database...</p>
      </div>
    );
  }

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <div>
          <h1>🎯 Goals Management (Database Connected)</h1>
          <p style={{ color: '#666', fontSize: '14px' }}>
            Data persisted in PostgreSQL • AI recommendations powered by GPT-4
          </p>
        </div>
        <button 
          onClick={() => setShowForm(!showForm)}
          style={{
            padding: '12px 24px',
            border: 'none',
            borderRadius: '8px',
            backgroundColor: '#1976d2',
            color: 'white',
            cursor: 'pointer',
            fontSize: '16px'
          }}
        >
          {showForm ? 'Cancel' : '+ Add New Goal'}
        </button>
      </div>

      {error && (
        <div style={{ 
          padding: '15px', 
          marginBottom: '20px',
          backgroundColor: '#ffebee', 
          border: '1px solid #f44336',
          borderRadius: '8px',
          color: '#c62828'
        }}>
          ❌ Error: {error}
        </div>
      )}

      {showForm && (
        <div style={{ 
          padding: '20px', 
          border: '1px solid #ddd', 
          borderRadius: '8px', 
          marginBottom: '20px',
          backgroundColor: '#f9f9f9'
        }}>
          <h3>🎯 Create New Goal (Saved to Database)</h3>
          <input
            type="text"
            placeholder="Goal title *"
            value={newGoal.title}
            onChange={(e) => setNewGoal({ ...newGoal, title: e.target.value })}
            style={{ 
              width: '100%', 
              padding: '12px', 
              marginBottom: '12px',
              border: '1px solid #ddd',
              borderRadius: '4px'
            }}
          />
          <textarea
            placeholder="Goal description"
            value={newGoal.description}
            onChange={(e) => setNewGoal({ ...newGoal, description: e.target.value })}
            style={{ 
              width: '100%', 
              height: '80px',
              padding: '12px', 
              marginBottom: '12px',
              border: '1px solid #ddd',
              borderRadius: '4px',
              resize: 'vertical'
            }}
          />
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: '12px', marginBottom: '12px' }}>
            <select
              value={newGoal.category}
              onChange={(e) => setNewGoal({ ...newGoal, category: e.target.value as any })}
              style={{ padding: '12px', border: '1px solid #ddd', borderRadius: '4px' }}
            >
              <option value="personal">Personal</option>
              <option value="career">Career</option>
              <option value="health">Health</option>
              <option value="education">Education</option>
              <option value="finance">Finance</option>
              <option value="business">Business</option>
            </select>
            <select
              value={newGoal.priority}
              onChange={(e) => setNewGoal({ ...newGoal, priority: e.target.value as any })}
              style={{ padding: '12px', border: '1px solid #ddd', borderRadius: '4px' }}
            >
              <option value="low">Low Priority</option>
              <option value="medium">Medium Priority</option>
              <option value="high">High Priority</option>
              <option value="critical">Critical Priority</option>
            </select>
            <input
              type="date"
              value={newGoal.due_date}
              onChange={(e) => setNewGoal({ ...newGoal, due_date: e.target.value })}
              style={{ padding: '12px', border: '1px solid #ddd', borderRadius: '4px' }}
            />
          </div>
          <button 
            onClick={handleCreateGoal}
            disabled={!newGoal.title || !newGoal.due_date}
            style={{
              padding: '10px 20px',
              border: 'none',
              borderRadius: '4px',
              backgroundColor: newGoal.title && newGoal.due_date ? '#4caf50' : '#ccc',
              color: 'white',
              cursor: newGoal.title && newGoal.due_date ? 'pointer' : 'not-allowed'
            }}
          >
            💾 Save to Database
          </button>
        </div>
      )}

      <div style={{ display: 'grid', gap: '20px' }}>
        {goals.map((goal: Goal) => (
          <div key={goal.id} style={{ 
            padding: '20px', 
            border: '1px solid #ddd', 
            borderRadius: '8px',
            backgroundColor: 'white'
          }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
              <div style={{ flex: 1 }}>
                <div style={{ display: 'flex', gap: '10px', marginBottom: '10px' }}>
                  <span style={{ 
                    padding: '4px 8px',
                    borderRadius: '4px',
                    fontSize: '12px',
                    backgroundColor: '#e3f2fd',
                    color: '#1976d2'
                  }}>
                    {goal.category}
                  </span>
                  <span style={{ 
                    padding: '4px 8px',
                    borderRadius: '4px',
                    fontSize: '12px',
                    backgroundColor: goal.priority === 'critical' ? '#ffebee' : goal.priority === 'high' ? '#fff3e0' : '#e8f5e8',
                    color: goal.priority === 'critical' ? '#c62828' : goal.priority === 'high' ? '#ef6c00' : '#2e7d32'
                  }}>
                    {goal.priority}
                  </span>
                </div>
                <h3>{goal.title}</h3>
                <p style={{ color: '#666', marginBottom: '15px' }}>{goal.description}</p>
                
                <div style={{ marginBottom: '15px' }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '8px' }}>
                    <span style={{ fontSize: '14px' }}>Progress: {goal.progress}%</span>
                    <div style={{ 
                      flex: 1,
                      height: '8px', 
                      backgroundColor: '#e0e0e0', 
                      borderRadius: '4px',
                      overflow: 'hidden'
                    }}>
                      <div style={{ 
                        width: `${goal.progress}%`, 
                        height: '100%', 
                        backgroundColor: '#4caf50',
                        transition: 'width 0.3s ease'
                      }}></div>
                    </div>
                  </div>
                  <div style={{ fontSize: '12px', color: '#666' }}>
                    Due: {new Date(goal.due_date).toLocaleDateString()} • 
                    Created: {new Date(goal.created_at).toLocaleDateString()}
                  </div>
                </div>

                {/* AI Recommendations */}
                {goal.ai_recommendations && goal.ai_recommendations.length > 0 && (
                  <div style={{ 
                    padding: '12px',
                    backgroundColor: '#e8f5e8',
                    borderRadius: '8px',
                    marginBottom: '15px'
                  }}>
                    <div style={{ fontWeight: 'bold', marginBottom: '8px', color: '#2e7d32' }}>
                      🤖 AI Recommendations:
                    </div>
                    <ul style={{ margin: 0, paddingLeft: '20px' }}>
                      {goal.ai_recommendations.map((rec, index) => (
                        <li key={index} style={{ marginBottom: '4px', fontSize: '14px' }}>
                          {rec}
                        </li>
                      ))}
                    </ul>
                  </div>
                )}

                <div style={{ display: 'flex', gap: '10px' }}>
                  <button 
                    onClick={() => setShowAIAnalysis({ 
                      goalId: goal.id, 
                      goalTitle: goal.title,
                      goalDescription: goal.description,
                      goalCategory: goal.category
                    })}
                    style={{
                      padding: '8px 16px',
                      border: 'none',
                      borderRadius: '4px',
                      backgroundColor: '#2196f3',
                      color: 'white',
                      cursor: 'pointer',
                      fontSize: '14px',
                      marginRight: '8px'
                    }}
                  >
                    🤖 Real-time AI Analysis
                  </button>
                  <button 
                    onClick={() => handleGetAIRecommendations(goal.id)}
                    disabled={aiLoading === goal.id}
                    style={{
                      padding: '8px 16px',
                      border: 'none',
                      borderRadius: '4px',
                      backgroundColor: aiLoading === goal.id ? '#ccc' : '#4caf50',
                      color: 'white',
                      cursor: aiLoading === goal.id ? 'not-allowed' : 'pointer',
                      fontSize: '14px'
                    }}
                  >
                    {aiLoading === goal.id ? '🔄 Quick Tips...' : '⚡ Quick Tips'}
                  </button>
                </div>
              </div>
              <button 
                onClick={() => handleDeleteGoal(goal.id)}
                style={{
                  padding: '8px 12px',
                  border: 'none',
                  borderRadius: '4px',
                  backgroundColor: '#f44336',
                  color: 'white',
                  cursor: 'pointer',
                  marginLeft: '15px'
                }}
              >
                🗑️ Delete
              </button>
            </div>
          </div>
        ))}
        
        {goals.length === 0 && (
          <div style={{ 
            textAlign: 'center', 
            padding: '50px',
            border: '2px dashed #ddd',
            borderRadius: '8px',
            color: '#666'
          }}>
            <h3>🎯 No Goals Yet</h3>
            <p>Click "Add New Goal" to create your first goal and see it saved to the database!</p>
          </div>
        )}
      </div>

      {/* Real-time AI Analysis Modal */}
      {showAIAnalysis && (
        <AIAnalysisStream
          goalId={showAIAnalysis.goalId}
          goalTitle={showAIAnalysis.goalTitle}
          goalDescription={showAIAnalysis.goalDescription}
          goalCategory={showAIAnalysis.goalCategory}
          onClose={() => setShowAIAnalysis(null)}
        />
      )}
    </div>
  );
};

// Enhanced Tasks with API integration
const Tasks: React.FC = () => {
  const { tasks, loading, error, createTask, updateTask, deleteTask } = useTasks();
  const [showForm, setShowForm] = useState(false);
  const [newTask, setNewTask] = useState<CreateTaskRequest>({
    title: '',
    description: '',
    priority: 'medium',
    due_date: ''
  });

  const handleCreateTask = async () => {
    if (!newTask.title || !newTask.due_date) return;
    
    try {
      await createTask(newTask);
      setNewTask({
        title: '',
        description: '',
        priority: 'medium',
        due_date: ''
      });
      setShowForm(false);
    } catch (err) {
      console.error('Failed to create task:', err);
    }
  };

  const handleToggleTask = async (task: Task) => {
    const newStatus = task.status === 'completed' ? 'todo' : 'completed';
    await updateTask(task.id, { status: newStatus });
  };

  const handleDeleteTask = async (id: string) => {
    if (window.confirm('Are you sure you want to delete this task?')) {
      await deleteTask(id);
    }
  };

  if (loading) {
    return (
      <div style={{ textAlign: 'center', padding: '50px' }}>
        <h2>🔄 Loading Tasks from Database...</h2>
        <p>Fetching your tasks from PostgreSQL...</p>
      </div>
    );
  }

  const completedTasks = tasks.filter(t => t.status === 'completed').length;
  const pendingTasks = tasks.filter(t => t.status !== 'completed').length;

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <div>
          <h1>✅ Task Management (Database Connected)</h1>
          <p style={{ color: '#666', fontSize: '14px' }}>
            {tasks.length} total tasks • {completedTasks} completed • {pendingTasks} pending
          </p>
        </div>
        <button 
          onClick={() => setShowForm(!showForm)}
          style={{
            padding: '12px 24px',
            border: 'none',
            borderRadius: '8px',
            backgroundColor: '#1976d2',
            color: 'white',
            cursor: 'pointer',
            fontSize: '16px'
          }}
        >
          {showForm ? 'Cancel' : '+ Add New Task'}
        </button>
      </div>

      {error && (
        <div style={{ 
          padding: '15px', 
          marginBottom: '20px',
          backgroundColor: '#ffebee', 
          border: '1px solid #f44336',
          borderRadius: '8px',
          color: '#c62828'
        }}>
          ❌ Error: {error}
        </div>
      )}

      {showForm && (
        <div style={{ 
          padding: '20px', 
          border: '1px solid #ddd', 
          borderRadius: '8px', 
          marginBottom: '20px',
          backgroundColor: '#f9f9f9'
        }}>
          <h3>✅ Create New Task (Saved to Database)</h3>
          <input
            type="text"
            placeholder="Task title *"
            value={newTask.title}
            onChange={(e) => setNewTask({ ...newTask, title: e.target.value })}
            style={{ 
              width: '100%', 
              padding: '12px', 
              marginBottom: '12px',
              border: '1px solid #ddd',
              borderRadius: '4px'
            }}
          />
          <textarea
            placeholder="Task description"
            value={newTask.description}
            onChange={(e) => setNewTask({ ...newTask, description: e.target.value })}
            style={{ 
              width: '100%', 
              height: '60px',
              padding: '12px', 
              marginBottom: '12px',
              border: '1px solid #ddd',
              borderRadius: '4px',
              resize: 'vertical'
            }}
          />
          <select
            value={newTask.goal_id || ''}
            onChange={(e) => setNewTask({ ...newTask, goal_id: e.target.value || undefined })}
            style={{ 
              width: '100%',
              padding: '12px', 
              marginBottom: '12px',
              border: '1px solid #ddd', 
              borderRadius: '4px' 
            }}
          >
            <option value="">🎯 Select Goal (Optional)</option>
            {goals.map((goal: Goal) => (
              <option key={goal.id} value={goal.id}>
                {goal.title} ({goal.category})
              </option>
            ))}
          </select>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px', marginBottom: '12px' }}>
            <select
              value={newTask.priority}
              onChange={(e) => setNewTask({ ...newTask, priority: e.target.value as any })}
              style={{ padding: '12px', border: '1px solid #ddd', borderRadius: '4px' }}
            >
              <option value="low">Low Priority</option>
              <option value="medium">Medium Priority</option>
              <option value="high">High Priority</option>
              <option value="critical">Critical Priority</option>
            </select>
            <input
              type="date"
              value={newTask.due_date}
              onChange={(e) => setNewTask({ ...newTask, due_date: e.target.value })}
              style={{ padding: '12px', border: '1px solid #ddd', borderRadius: '4px' }}
            />
          </div>
          <button 
            onClick={handleCreateTask}
            disabled={!newTask.title || !newTask.due_date}
            style={{
              padding: '10px 20px',
              border: 'none',
              borderRadius: '4px',
              backgroundColor: newTask.title && newTask.due_date ? '#4caf50' : '#ccc',
              color: 'white',
              cursor: newTask.title && newTask.due_date ? 'pointer' : 'not-allowed'
            }}
          >
            💾 Save to Database
          </button>
        </div>
      )}

      <div style={{ display: 'grid', gap: '15px' }}>
        {tasks.map((task: Task) => (
          <div key={task.id} style={{ 
            padding: '15px', 
            border: '1px solid #ddd', 
            borderRadius: '8px',
            backgroundColor: task.status === 'completed' ? '#f0f8f0' : 'white',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between'
          }}>
            <div style={{ display: 'flex', alignItems: 'center', flex: 1 }}>
              <input
                type="checkbox"
                checked={task.status === 'completed'}
                onChange={() => handleToggleTask(task)}
                style={{ marginRight: '15px', transform: 'scale(1.3)' }}
              />
              <div style={{ flex: 1 }}>
                <div style={{ 
                  fontSize: '16px',
                  fontWeight: '500',
                  textDecoration: task.status === 'completed' ? 'line-through' : 'none',
                  marginBottom: '4px'
                }}>
                  {task.title}
                </div>
                {task.description && (
                  <div style={{ fontSize: '14px', color: '#666', marginBottom: '4px' }}>
                    {task.description}
                  </div>
                )}
                <div style={{ fontSize: '12px', color: '#666' }}>
                  Priority: <span style={{ 
                    color: task.priority === 'critical' ? 'red' : task.priority === 'high' ? 'orange' : 'green' 
                  }}>{task.priority}</span> • 
                  Due: {new Date(task.due_date).toLocaleDateString()} • 
                  Created: {new Date(task.created_at).toLocaleDateString()}
                </div>
              </div>
            </div>
            <button 
              onClick={() => handleDeleteTask(task.id)}
              style={{
                padding: '6px 10px',
                border: 'none',
                borderRadius: '4px',
                backgroundColor: '#f44336',
                color: 'white',
                cursor: 'pointer',
                fontSize: '12px',
                marginLeft: '15px'
              }}
            >
              🗑️ Delete
            </button>
          </div>
        ))}
        
        {tasks.length === 0 && (
          <div style={{ 
            textAlign: 'center', 
            padding: '50px',
            border: '2px dashed #ddd',
            borderRadius: '8px',
            color: '#666'
          }}>
            <h3>✅ No Tasks Yet</h3>
            <p>Click "Add New Task" to create your first task and see it saved to the database!</p>
          </div>
        )}
      </div>
    </div>
  );
};

// Main App Component
const App: React.FC = () => {
  const [isDarkMode, setIsDarkMode] = useState(false);
  const goalsData = useGoals();
  const tasksData = useTasks();

  // Hide loading screen
  React.useEffect(() => {
    const loader = document.getElementById('initial-loader');
    if (loader) {
      loader.style.display = 'none';
    }
    document.body.classList.add('app-loaded');
  }, []);

  const currentTheme = isDarkMode ? darkTheme : lightTheme;
  const toggleTheme = () => setIsDarkMode(!isDarkMode);

  // API status for sidebar
  const apiStatus = {
    loading: goalsData.loading || tasksData.loading,
    error: goalsData.error || tasksData.error,
    lastAction: null // You can track this if needed
  };

  return (
    <ThemeProvider theme={currentTheme}>
      <CssBaseline />
      <Router>
        <Routes>
          <Route path="/" element={
            <Layout isDarkMode={isDarkMode} toggleTheme={toggleTheme} apiStatus={apiStatus}>
              <Navigate to="/dashboard" replace />
            </Layout>
          } />
          <Route path="/dashboard" element={
            <Layout isDarkMode={isDarkMode} toggleTheme={toggleTheme} apiStatus={apiStatus}>
              <Dashboard goalsData={goalsData} tasksData={tasksData} />
            </Layout>
          } />
          <Route path="/goals" element={
            <Layout isDarkMode={isDarkMode} toggleTheme={toggleTheme} apiStatus={apiStatus}>
              <Goals />
            </Layout>
          } />
          <Route path="/tasks" element={
            <Layout isDarkMode={isDarkMode} toggleTheme={toggleTheme} apiStatus={apiStatus}>
              <Tasks />
            </Layout>
          } />
        </Routes>
      </Router>
    </ThemeProvider>
  );
};

export default App;