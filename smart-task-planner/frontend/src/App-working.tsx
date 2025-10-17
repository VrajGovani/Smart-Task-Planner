import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider, CssBaseline, Box } from '@mui/material';

// Theme
import { lightTheme, darkTheme } from './theme';

// Pages - Let's create simple inline components first
const Layout: React.FC<{ isDarkMode: boolean; toggleTheme: () => void; children: React.ReactNode }> = ({ 
  isDarkMode, 
  toggleTheme, 
  children 
}) => {
  return (
    <Box sx={{ display: 'flex', minHeight: '100vh' }}>
      {/* Sidebar */}
      <Box
        sx={{
          width: 280,
          bgcolor: 'background.paper',
          borderRight: 1,
          borderColor: 'divider',
          p: 2,
        }}
      >
        <Box sx={{ mb: 4 }}>
          <h2>🎯 Smart Task Planner</h2>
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
                🎯 Goals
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
                ✅ Tasks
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
      </Box>

      {/* Main Content */}
      <Box sx={{ flexGrow: 1, p: 3 }}>
        {children}
      </Box>
    </Box>
  );
};

const Dashboard: React.FC = () => (
  <div>
    <h1>📊 Dashboard</h1>
    <div style={{ display: 'grid', gap: '20px', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))' }}>
      <div style={{ padding: '20px', border: '1px solid #ddd', borderRadius: '8px' }}>
        <h3>📈 Stats</h3>
        <p>Active Goals: <strong>5</strong></p>
        <p>Completed Tasks: <strong>12</strong></p>
        <p>Productivity Score: <strong>85%</strong></p>
      </div>
      <div style={{ padding: '20px', border: '1px solid #ddd', borderRadius: '8px' }}>
        <h3>⚡ Quick Actions</h3>
        <button 
          style={{ 
            marginRight: '10px', 
            marginBottom: '10px',
            padding: '8px 16px',
            border: 'none',
            borderRadius: '4px',
            backgroundColor: '#1976d2',
            color: 'white',
            cursor: 'pointer'
          }}
          onClick={() => window.location.href = '/goals'}
        >
          Add Goal
        </button>
        <button 
          style={{ 
            marginRight: '10px', 
            marginBottom: '10px',
            padding: '8px 16px',
            border: 'none',
            borderRadius: '4px',
            backgroundColor: '#388e3c',
            color: 'white',
            cursor: 'pointer'
          }}
          onClick={() => window.location.href = '/tasks'}
        >
          Add Task
        </button>
      </div>
    </div>
  </div>
);

const Goals: React.FC = () => {
  const [goals, setGoals] = useState([
    { id: 1, title: 'Learn React Development', progress: 75, priority: 'High' },
    { id: 2, title: 'Launch Personal Business', progress: 30, priority: 'Critical' },
    { id: 3, title: 'Complete Marathon Training', progress: 45, priority: 'Medium' }
  ]);

  const [showForm, setShowForm] = useState(false);
  const [newGoal, setNewGoal] = useState({ title: '', priority: 'Medium' });

  const addGoal = () => {
    if (newGoal.title) {
      setGoals([...goals, { 
        id: Date.now(), 
        title: newGoal.title, 
        progress: 0, 
        priority: newGoal.priority 
      }]);
      setNewGoal({ title: '', priority: 'Medium' });
      setShowForm(false);
    }
  };

  const deleteGoal = (id: number) => {
    setGoals(goals.filter(g => g.id !== id));
  };

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <h1>🎯 Goals Management</h1>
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

      {showForm && (
        <div style={{ 
          padding: '20px', 
          border: '1px solid #ddd', 
          borderRadius: '8px', 
          marginBottom: '20px',
          backgroundColor: '#f9f9f9'
        }}>
          <h3>Create New Goal</h3>
          <input
            type="text"
            placeholder="Goal title"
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
          <select
            value={newGoal.priority}
            onChange={(e) => setNewGoal({ ...newGoal, priority: e.target.value })}
            style={{ 
              width: '100%', 
              padding: '12px', 
              marginBottom: '12px',
              border: '1px solid #ddd',
              borderRadius: '4px'
            }}
          >
            <option value="Low">Low Priority</option>
            <option value="Medium">Medium Priority</option>
            <option value="High">High Priority</option>
            <option value="Critical">Critical Priority</option>
          </select>
          <button 
            onClick={addGoal}
            style={{
              padding: '10px 20px',
              border: 'none',
              borderRadius: '4px',
              backgroundColor: '#4caf50',
              color: 'white',
              cursor: 'pointer',
              marginRight: '10px'
            }}
          >
            Create Goal
          </button>
        </div>
      )}

      <div style={{ display: 'grid', gap: '20px' }}>
        {goals.map(goal => (
          <div key={goal.id} style={{ 
            padding: '20px', 
            border: '1px solid #ddd', 
            borderRadius: '8px',
            backgroundColor: 'white'
          }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <h3>{goal.title}</h3>
                <p>Priority: <span style={{ 
                  color: goal.priority === 'Critical' ? 'red' : goal.priority === 'High' ? 'orange' : 'green' 
                }}>{goal.priority}</span></p>
                <div style={{ marginTop: '10px' }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
                    <span>Progress: {goal.progress}%</span>
                    <div style={{ 
                      width: '200px', 
                      height: '8px', 
                      backgroundColor: '#e0e0e0', 
                      borderRadius: '4px',
                      overflow: 'hidden'
                    }}>
                      <div style={{ 
                        width: `${goal.progress}%`, 
                        height: '100%', 
                        backgroundColor: '#4caf50' 
                      }}></div>
                    </div>
                  </div>
                </div>
              </div>
              <button 
                onClick={() => deleteGoal(goal.id)}
                style={{
                  padding: '8px 12px',
                  border: 'none',
                  borderRadius: '4px',
                  backgroundColor: '#f44336',
                  color: 'white',
                  cursor: 'pointer'
                }}
              >
                Delete
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

const Tasks: React.FC = () => {
  const [tasks, setTasks] = useState([
    { id: 1, title: 'Complete React Tutorial', completed: false, priority: 'High' },
    { id: 2, title: 'Create Business Plan', completed: false, priority: 'Critical' },
    { id: 3, title: 'Morning Run', completed: true, priority: 'Medium' }
  ]);

  const [showForm, setShowForm] = useState(false);
  const [newTask, setNewTask] = useState({ title: '', priority: 'Medium' });

  const addTask = () => {
    if (newTask.title) {
      setTasks([...tasks, { 
        id: Date.now(), 
        title: newTask.title, 
        completed: false, 
        priority: newTask.priority 
      }]);
      setNewTask({ title: '', priority: 'Medium' });
      setShowForm(false);
    }
  };

  const toggleTask = (id: number) => {
    setTasks(tasks.map(task => 
      task.id === id ? { ...task, completed: !task.completed } : task
    ));
  };

  const deleteTask = (id: number) => {
    setTasks(tasks.filter(t => t.id !== id));
  };

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <h1>✅ Task Management</h1>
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

      {showForm && (
        <div style={{ 
          padding: '20px', 
          border: '1px solid #ddd', 
          borderRadius: '8px', 
          marginBottom: '20px',
          backgroundColor: '#f9f9f9'
        }}>
          <h3>Create New Task</h3>
          <input
            type="text"
            placeholder="Task title"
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
          <select
            value={newTask.priority}
            onChange={(e) => setNewTask({ ...newTask, priority: e.target.value })}
            style={{ 
              width: '100%', 
              padding: '12px', 
              marginBottom: '12px',
              border: '1px solid #ddd',
              borderRadius: '4px'
            }}
          >
            <option value="Low">Low Priority</option>
            <option value="Medium">Medium Priority</option>
            <option value="High">High Priority</option>
            <option value="Critical">Critical Priority</option>
          </select>
          <button 
            onClick={addTask}
            style={{
              padding: '10px 20px',
              border: 'none',
              borderRadius: '4px',
              backgroundColor: '#4caf50',
              color: 'white',
              cursor: 'pointer'
            }}
          >
            Create Task
          </button>
        </div>
      )}

      <div style={{ display: 'grid', gap: '15px' }}>
        {tasks.map(task => (
          <div key={task.id} style={{ 
            padding: '15px', 
            border: '1px solid #ddd', 
            borderRadius: '8px',
            backgroundColor: task.completed ? '#f0f8f0' : 'white',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between'
          }}>
            <div style={{ display: 'flex', alignItems: 'center' }}>
              <input
                type="checkbox"
                checked={task.completed}
                onChange={() => toggleTask(task.id)}
                style={{ marginRight: '15px', transform: 'scale(1.2)' }}
              />
              <div>
                <span style={{ 
                  textDecoration: task.completed ? 'line-through' : 'none',
                  fontSize: '16px',
                  fontWeight: '500'
                }}>
                  {task.title}
                </span>
                <div style={{ fontSize: '14px', marginTop: '4px' }}>
                  Priority: <span style={{ 
                    color: task.priority === 'Critical' ? 'red' : task.priority === 'High' ? 'orange' : 'green' 
                  }}>{task.priority}</span>
                </div>
              </div>
            </div>
            <button 
              onClick={() => deleteTask(task.id)}
              style={{
                padding: '6px 10px',
                border: 'none',
                borderRadius: '4px',
                backgroundColor: '#f44336',
                color: 'white',
                cursor: 'pointer',
                fontSize: '12px'
              }}
            >
              Delete
            </button>
          </div>
        ))}
      </div>
    </div>
  );
};

// Main App Component
const App: React.FC = () => {
  const [isDarkMode, setIsDarkMode] = useState(false);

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

  return (
    <ThemeProvider theme={currentTheme}>
      <CssBaseline />
      <Router>
        <Routes>
          <Route path="/" element={
            <Layout isDarkMode={isDarkMode} toggleTheme={toggleTheme}>
              <Navigate to="/dashboard" replace />
            </Layout>
          } />
          <Route path="/dashboard" element={
            <Layout isDarkMode={isDarkMode} toggleTheme={toggleTheme}>
              <Dashboard />
            </Layout>
          } />
          <Route path="/goals" element={
            <Layout isDarkMode={isDarkMode} toggleTheme={toggleTheme}>
              <Goals />
            </Layout>
          } />
          <Route path="/tasks" element={
            <Layout isDarkMode={isDarkMode} toggleTheme={toggleTheme}>
              <Tasks />
            </Layout>
          } />
        </Routes>
      </Router>
    </ThemeProvider>
  );
};

export default App;