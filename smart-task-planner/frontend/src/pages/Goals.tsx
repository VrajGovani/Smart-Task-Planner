/**
 * Goals Page Component
 * 
 * Comprehensive goal management interface with AI-powered features
 */

import React, { useState } from 'react';
import {
  Box,
  Typography,
  Button,
  Card,
  CardContent,
  CardActions,
  Grid,
  Chip,
  LinearProgress,
  IconButton,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Alert,
  Fab,
  useTheme,
  alpha,
} from '@mui/material';

// Icons
import {
  Add as AddIcon,
  Edit as EditIcon,
  Delete as DeleteIcon,
  Schedule as ScheduleIcon,
  Psychology as AIIcon,
} from '@mui/icons-material';

// ============================================================================
// TYPES
// ============================================================================

interface Goal {
  id: string;
  title: string;
  description: string;
  category: 'career' | 'health' | 'education' | 'finance' | 'personal' | 'business';
  priority: 'low' | 'medium' | 'high' | 'critical';
  status: 'planning' | 'active' | 'paused' | 'completed';
  progress: number;
  dueDate: string;
  aiRecommendations?: string[];
}

// ============================================================================
// MOCK DATA
// ============================================================================

const mockGoals: Goal[] = [
  {
    id: '1',
    title: 'Learn Advanced React Development',
    description: 'Master React hooks, context, and advanced patterns for building scalable applications',
    category: 'education',
    priority: 'high',
    status: 'active',
    progress: 65,
    dueDate: '2025-12-31',
    aiRecommendations: [
      'Break down into weekly learning modules',
      'Practice with real projects',
      'Join React community discussions'
    ]
  },
  {
    id: '2',
    title: 'Launch Personal Business',
    description: 'Start my own consulting business and acquire first 5 clients',
    category: 'business',
    priority: 'critical',
    status: 'active',
    progress: 30,
    dueDate: '2025-11-15',
    aiRecommendations: [
      'Create detailed business plan',
      'Build professional website',
      'Network with potential clients'
    ]
  },
  {
    id: '3',
    title: 'Complete Marathon Training',
    description: 'Train for and complete a full 26.2 mile marathon race',
    category: 'health',
    priority: 'medium',
    status: 'active',
    progress: 45,
    dueDate: '2026-03-01',
    aiRecommendations: [
      'Follow structured training plan',
      'Monitor heart rate and recovery',
      'Focus on nutrition and hydration'
    ]
  }
];

// ============================================================================
// GOALS COMPONENT
// ============================================================================

const Goals: React.FC = () => {
  const theme = useTheme();
  const [goals, setGoals] = useState<Goal[]>(mockGoals);
  const [openDialog, setOpenDialog] = useState(false);
  const [editingGoal, setEditingGoal] = useState<Goal | null>(null);
  const [aiAnalysisLoading, setAiAnalysisLoading] = useState(false);

  // Form state
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    category: 'personal' as Goal['category'],
    priority: 'medium' as Goal['priority'],
    dueDate: '',
  });

  const handleOpenDialog = (goal?: Goal) => {
    if (goal) {
      setEditingGoal(goal);
      setFormData({
        title: goal.title,
        description: goal.description,
        category: goal.category,
        priority: goal.priority,
        dueDate: goal.dueDate,
      });
    } else {
      setEditingGoal(null);
      setFormData({
        title: '',
        description: '',
        category: 'personal',
        priority: 'medium',
        dueDate: '',
      });
    }
    setOpenDialog(true);
  };

  const handleCloseDialog = () => {
    setOpenDialog(false);
    setEditingGoal(null);
  };

  const handleSubmit = () => {
    const newGoal: Goal = {
      id: editingGoal ? editingGoal.id : Date.now().toString(),
      ...formData,
      status: 'planning',
      progress: editingGoal ? editingGoal.progress : 0,
      aiRecommendations: [],
    };

    if (editingGoal) {
      setGoals(goals.map(g => g.id === editingGoal.id ? newGoal : g));
    } else {
      setGoals([...goals, newGoal]);
    }

    handleCloseDialog();
  };

  const handleDeleteGoal = (goalId: string) => {
    setGoals(goals.filter(g => g.id !== goalId));
  };

  const getAIAnalysis = async (goalId: string) => {
    setAiAnalysisLoading(true);
    // Simulate AI analysis
    setTimeout(() => {
      const updatedGoals = goals.map(goal => {
        if (goal.id === goalId) {
          return {
            ...goal,
            aiRecommendations: [
              'Set weekly milestones for better tracking',
              'Allocate 2-3 hours daily for focused work',
              'Connect with mentors in this field',
              'Create accountability partnerships'
            ]
          };
        }
        return goal;
      });
      setGoals(updatedGoals);
      setAiAnalysisLoading(false);
    }, 2000);
  };

  const getCategoryColor = (category: Goal['category']) => {
    const colors = {
      career: theme.palette.primary.main,
      health: theme.palette.success.main,
      education: theme.palette.info.main,
      finance: theme.palette.warning.main,
      personal: theme.palette.secondary.main,
      business: theme.palette.error.main,
    };
    return colors[category];
  };

  const getPriorityColor = (priority: Goal['priority']) => {
    const colors = {
      low: theme.palette.success.main,
      medium: theme.palette.warning.main,
      high: theme.palette.error.main,
      critical: theme.palette.error.dark,
    };
    return colors[priority];
  };

  return (
    <Box>
      {/* Header Section */}
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
        <Box>
          <Typography variant="h4" gutterBottom fontWeight="bold">
            Goals Management 🎯
          </Typography>
          <Typography variant="subtitle1" color="textSecondary">
            Create, track, and achieve your goals with AI assistance
          </Typography>
        </Box>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          onClick={() => handleOpenDialog()}
          sx={{ minWidth: 160 }}
        >
          Add New Goal
        </Button>
      </Box>

      {/* Stats Cards */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ textAlign: 'center', p: 2 }}>
            <Typography variant="h3" color="primary" fontWeight="bold">
              {goals.length}
            </Typography>
            <Typography variant="body2" color="textSecondary">
              Total Goals
            </Typography>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ textAlign: 'center', p: 2 }}>
            <Typography variant="h3" color="success.main" fontWeight="bold">
              {goals.filter(g => g.status === 'active').length}
            </Typography>
            <Typography variant="body2" color="textSecondary">
              Active Goals
            </Typography>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ textAlign: 'center', p: 2 }}>
            <Typography variant="h3" color="warning.main" fontWeight="bold">
              {Math.round(goals.reduce((acc, g) => acc + g.progress, 0) / goals.length)}%
            </Typography>
            <Typography variant="body2" color="textSecondary">
              Average Progress
            </Typography>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ textAlign: 'center', p: 2 }}>
            <Typography variant="h3" color="error.main" fontWeight="bold">
              {goals.filter(g => g.priority === 'high' || g.priority === 'critical').length}
            </Typography>
            <Typography variant="body2" color="textSecondary">
              High Priority
            </Typography>
          </Card>
        </Grid>
      </Grid>

      {/* Goals Grid */}
      <Grid container spacing={3}>
        {goals.map((goal) => (
          <Grid item xs={12} md={6} lg={4} key={goal.id}>
            <Card 
              sx={{ 
                height: '100%', 
                display: 'flex', 
                flexDirection: 'column',
                '&:hover': {
                  transform: 'translateY(-4px)',
                  transition: 'transform 0.2s ease-in-out',
                }
              }}
            >
              <CardContent sx={{ flexGrow: 1 }}>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', mb: 2 }}>
                  <Chip
                    label={goal.category}
                    size="small"
                    sx={{ 
                      bgcolor: alpha(getCategoryColor(goal.category), 0.1),
                      color: getCategoryColor(goal.category)
                    }}
                  />
                  <Chip
                    label={goal.priority}
                    size="small"
                    sx={{ 
                      bgcolor: alpha(getPriorityColor(goal.priority), 0.1),
                      color: getPriorityColor(goal.priority)
                    }}
                  />
                </Box>

                <Typography variant="h6" gutterBottom fontWeight="bold">
                  {goal.title}
                </Typography>

                <Typography variant="body2" color="textSecondary" sx={{ mb: 2 }}>
                  {goal.description}
                </Typography>

                <Box sx={{ mb: 2 }}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 1 }}>
                    <Typography variant="body2" fontWeight="medium">
                      Progress
                    </Typography>
                    <Typography variant="body2" color="primary" fontWeight="bold">
                      {goal.progress}%
                    </Typography>
                  </Box>
                  <LinearProgress 
                    variant="determinate" 
                    value={goal.progress} 
                    sx={{ height: 8, borderRadius: 4 }}
                  />
                </Box>

                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2 }}>
                  <ScheduleIcon sx={{ fontSize: 16, color: 'text.secondary' }} />
                  <Typography variant="caption" color="textSecondary">
                    Due: {new Date(goal.dueDate).toLocaleDateString()}
                  </Typography>
                </Box>

                {goal.aiRecommendations && goal.aiRecommendations.length > 0 && (
                  <Alert 
                    icon={<AIIcon />} 
                    severity="info" 
                    sx={{ mt: 2 }}
                  >
                    <Typography variant="caption" fontWeight="bold">
                      AI Recommendations:
                    </Typography>
                    <ul style={{ margin: '4px 0 0 0', paddingLeft: '16px' }}>
                      {goal.aiRecommendations.slice(0, 2).map((rec, index) => (
                        <li key={index}>
                          <Typography variant="caption">{rec}</Typography>
                        </li>
                      ))}
                    </ul>
                  </Alert>
                )}
              </CardContent>

              <CardActions sx={{ justifyContent: 'space-between', p: 2 }}>
                <Button
                  size="small"
                  startIcon={<AIIcon />}
                  onClick={() => getAIAnalysis(goal.id)}
                  disabled={aiAnalysisLoading}
                >
                  AI Analysis
                </Button>
                <Box>
                  <IconButton size="small" onClick={() => handleOpenDialog(goal)}>
                    <EditIcon />
                  </IconButton>
                  <IconButton size="small" onClick={() => handleDeleteGoal(goal.id)}>
                    <DeleteIcon />
                  </IconButton>
                </Box>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Floating Action Button */}
      <Fab
        color="primary"
        aria-label="add goal"
        sx={{ position: 'fixed', bottom: 24, right: 24 }}
        onClick={() => handleOpenDialog()}
      >
        <AddIcon />
      </Fab>

      {/* Add/Edit Goal Dialog */}
      <Dialog open={openDialog} onClose={handleCloseDialog} maxWidth="md" fullWidth>
        <DialogTitle>
          {editingGoal ? 'Edit Goal' : 'Create New Goal'}
        </DialogTitle>
        <DialogContent>
          <Box sx={{ pt: 1 }}>
            <TextField
              fullWidth
              label="Goal Title"
              value={formData.title}
              onChange={(e) => setFormData({ ...formData, title: e.target.value })}
              sx={{ mb: 3 }}
            />
            
            <TextField
              fullWidth
              label="Description"
              multiline
              rows={3}
              value={formData.description}
              onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              sx={{ mb: 3 }}
            />

            <Grid container spacing={2} sx={{ mb: 3 }}>
              <Grid item xs={12} sm={6}>
                <FormControl fullWidth>
                  <InputLabel>Category</InputLabel>
                  <Select
                    value={formData.category}
                    label="Category"
                    onChange={(e) => setFormData({ ...formData, category: e.target.value as Goal['category'] })}
                  >
                    <MenuItem value="career">Career</MenuItem>
                    <MenuItem value="health">Health</MenuItem>
                    <MenuItem value="education">Education</MenuItem>
                    <MenuItem value="finance">Finance</MenuItem>
                    <MenuItem value="personal">Personal</MenuItem>
                    <MenuItem value="business">Business</MenuItem>
                  </Select>
                </FormControl>
              </Grid>
              <Grid item xs={12} sm={6}>
                <FormControl fullWidth>
                  <InputLabel>Priority</InputLabel>
                  <Select
                    value={formData.priority}
                    label="Priority"
                    onChange={(e) => setFormData({ ...formData, priority: e.target.value as Goal['priority'] })}
                  >
                    <MenuItem value="low">Low</MenuItem>
                    <MenuItem value="medium">Medium</MenuItem>
                    <MenuItem value="high">High</MenuItem>
                    <MenuItem value="critical">Critical</MenuItem>
                  </Select>
                </FormControl>
              </Grid>
            </Grid>

            <TextField
              fullWidth
              label="Due Date"
              type="date"
              value={formData.dueDate}
              onChange={(e) => setFormData({ ...formData, dueDate: e.target.value })}
              InputLabelProps={{ shrink: true }}
            />
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={handleCloseDialog}>Cancel</Button>
          <Button onClick={handleSubmit} variant="contained">
            {editingGoal ? 'Update Goal' : 'Create Goal'}
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default Goals;