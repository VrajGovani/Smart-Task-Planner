/**
 * Tasks Page Component
 * 
 * Task management with AI-powered scheduling and prioritization
 */

import React, { useState } from 'react';
import {
  Box,
  Typography,
  Button,
  Card,
  CardContent,
  Grid,
  Chip,
  IconButton,
  Checkbox,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  ListItemSecondaryAction,
  Paper,
  alpha,
  useTheme,
} from '@mui/material';

// Icons
import {
  Add as AddIcon,
  Schedule as ScheduleIcon,
  Edit as EditIcon,
  Delete as DeleteIcon,
  CheckCircle as CheckIcon,
} from '@mui/icons-material';

interface Task {
  id: string;
  title: string;
  description: string;
  priority: 'low' | 'medium' | 'high' | 'critical';
  status: 'todo' | 'in-progress' | 'completed';
  dueDate: string;
  goalId?: string;
}

const mockTasks: Task[] = [
  {
    id: '1',
    title: 'Complete React Hooks Tutorial',
    description: 'Learn useState, useEffect, and custom hooks',
    priority: 'high',
    status: 'in-progress',
    dueDate: '2025-10-15',
    goalId: '1'
  },
  {
    id: '2',
    title: 'Create Business Plan Draft',
    description: 'Outline business model and financial projections',
    priority: 'critical',
    status: 'todo',
    dueDate: '2025-10-20',
    goalId: '2'
  },
  {
    id: '3',
    title: '5K Training Run',
    description: 'Complete 5 kilometer training run',
    priority: 'medium',
    status: 'completed',
    dueDate: '2025-10-12',
    goalId: '3'
  },
  {
    id: '4',
    title: 'Research Market Competitors',
    description: 'Analyze competitor pricing and services',
    priority: 'high',
    status: 'todo',
    dueDate: '2025-10-18',
    goalId: '2'
  },
  {
    id: '5',
    title: 'Build Portfolio Website',
    description: 'Create professional portfolio with React',
    priority: 'medium',
    status: 'in-progress',
    dueDate: '2025-11-01',
    goalId: '1'
  }
];

const Tasks: React.FC = () => {
  const theme = useTheme();
  const [tasks, setTasks] = useState<Task[]>(mockTasks);
  const [filter, setFilter] = useState<'all' | 'todo' | 'in-progress' | 'completed'>('all');

  const handleToggleTask = (taskId: string) => {
    setTasks(tasks.map(task => {
      if (task.id === taskId) {
        return {
          ...task,
          status: task.status === 'completed' ? 'todo' : 'completed'
        };
      }
      return task;
    }));
  };

  const getPriorityColor = (priority: Task['priority']) => {
    const colors = {
      low: theme.palette.success.main,
      medium: theme.palette.warning.main,
      high: theme.palette.error.main,
      critical: theme.palette.error.dark,
    };
    return colors[priority];
  };

  const getStatusColor = (status: Task['status']) => {
    const colors = {
      todo: theme.palette.grey[500],
      'in-progress': theme.palette.info.main,
      completed: theme.palette.success.main,
    };
    return colors[status];
  };

  const filteredTasks = tasks.filter(task => filter === 'all' || task.status === filter);

  return (
    <Box>
      {/* Header Section */}
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
        <Box>
          <Typography variant="h4" gutterBottom fontWeight="bold">
            Task Management ✅
          </Typography>
          <Typography variant="subtitle1" color="textSecondary">
            Organize and prioritize your tasks with intelligent scheduling
          </Typography>
        </Box>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          sx={{ minWidth: 160 }}
        >
          Add New Task
        </Button>
      </Box>

      {/* Stats Cards */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ textAlign: 'center', p: 2 }}>
            <Typography variant="h3" color="primary" fontWeight="bold">
              {tasks.filter(t => t.status === 'todo').length}
            </Typography>
            <Typography variant="body2" color="textSecondary">
              To Do
            </Typography>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ textAlign: 'center', p: 2 }}>
            <Typography variant="h3" color="info.main" fontWeight="bold">
              {tasks.filter(t => t.status === 'in-progress').length}
            </Typography>
            <Typography variant="body2" color="textSecondary">
              In Progress
            </Typography>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ textAlign: 'center', p: 2 }}>
            <Typography variant="h3" color="success.main" fontWeight="bold">
              {tasks.filter(t => t.status === 'completed').length}
            </Typography>
            <Typography variant="body2" color="textSecondary">
              Completed
            </Typography>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ textAlign: 'center', p: 2 }}>
            <Typography variant="h3" color="error.main" fontWeight="bold">
              {tasks.filter(t => t.priority === 'high' || t.priority === 'critical').length}
            </Typography>
            <Typography variant="body2" color="textSecondary">
              High Priority
            </Typography>
          </Card>
        </Grid>
      </Grid>

      {/* Filter Buttons */}
      <Box sx={{ mb: 3 }}>
        <Button
          variant={filter === 'all' ? 'contained' : 'outlined'}
          onClick={() => setFilter('all')}
          sx={{ mr: 1 }}
        >
          All Tasks
        </Button>
        <Button
          variant={filter === 'todo' ? 'contained' : 'outlined'}
          onClick={() => setFilter('todo')}
          sx={{ mr: 1 }}
        >
          To Do
        </Button>
        <Button
          variant={filter === 'in-progress' ? 'contained' : 'outlined'}
          onClick={() => setFilter('in-progress')}
          sx={{ mr: 1 }}
        >
          In Progress
        </Button>
        <Button
          variant={filter === 'completed' ? 'contained' : 'outlined'}
          onClick={() => setFilter('completed')}
        >
          Completed
        </Button>
      </Box>

      {/* Tasks List */}
      <Card>
        <CardContent sx={{ p: 0 }}>
          <List>
            {filteredTasks.map((task, index) => (
              <ListItem
                key={task.id}
                sx={{
                  borderBottom: index < filteredTasks.length - 1 ? `1px solid ${theme.palette.divider}` : 'none',
                  '&:hover': {
                    bgcolor: alpha(theme.palette.primary.main, 0.04),
                  },
                }}
              >
                <ListItemIcon>
                  <Checkbox
                    checked={task.status === 'completed'}
                    onChange={() => handleToggleTask(task.id)}
                    icon={<CheckIcon color="disabled" />}
                    checkedIcon={<CheckIcon color="success" />}
                  />
                </ListItemIcon>
                
                <ListItemText
                  primary={
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <Typography
                        variant="subtitle1"
                        sx={{
                          textDecoration: task.status === 'completed' ? 'line-through' : 'none',
                          opacity: task.status === 'completed' ? 0.6 : 1,
                        }}
                      >
                        {task.title}
                      </Typography>
                      <Chip
                        label={task.priority}
                        size="small"
                        sx={{
                          bgcolor: alpha(getPriorityColor(task.priority), 0.1),
                          color: getPriorityColor(task.priority),
                          fontSize: '0.7rem',
                        }}
                      />
                      <Chip
                        label={task.status.replace('-', ' ')}
                        size="small"
                        sx={{
                          bgcolor: alpha(getStatusColor(task.status), 0.1),
                          color: getStatusColor(task.status),
                          fontSize: '0.7rem',
                        }}
                      />
                    </Box>
                  }
                  secondary={
                    <Box sx={{ mt: 1 }}>
                      <Typography variant="body2" color="textSecondary">
                        {task.description}
                      </Typography>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mt: 1 }}>
                        <ScheduleIcon sx={{ fontSize: 14, color: 'text.secondary' }} />
                        <Typography variant="caption" color="textSecondary">
                          Due: {new Date(task.dueDate).toLocaleDateString()}
                        </Typography>
                      </Box>
                    </Box>
                  }
                />
                
                <ListItemSecondaryAction>
                  <IconButton size="small" sx={{ mr: 1 }}>
                    <EditIcon />
                  </IconButton>
                  <IconButton size="small">
                    <DeleteIcon />
                  </IconButton>
                </ListItemSecondaryAction>
              </ListItem>
            ))}
          </List>
        </CardContent>
      </Card>

      {/* AI Suggestions */}
      <Paper
        sx={{
          mt: 4,
          p: 3,
          bgcolor: alpha(theme.palette.info.main, 0.05),
          border: `1px solid ${alpha(theme.palette.info.main, 0.2)}`,
        }}
      >
        <Typography variant="h6" color="info.main" gutterBottom>
          🤖 AI Task Recommendations
        </Typography>
        <Typography variant="body2" color="textSecondary">
          • Focus on high-priority tasks first thing in the morning when your energy is highest
        </Typography>
        <Typography variant="body2" color="textSecondary">
          • Break down "Create Business Plan Draft" into smaller subtasks for better progress tracking
        </Typography>
        <Typography variant="body2" color="textSecondary">
          • Consider grouping related tasks like "Research Market Competitors" and "Create Business Plan Draft"
        </Typography>
      </Paper>
    </Box>
  );
};

export default Tasks;