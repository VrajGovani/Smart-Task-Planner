/**
 * Dashboard Page Component
 * 
 * Main dashboard with overview cards, charts, and quick actions
 */

import React from 'react';
import {
  Box,
  Grid,
  Card,
  CardContent,
  Typography,
  Paper,
  Button,
  useTheme,
  alpha,
} from '@mui/material';

// Icons
import {
  TrendingUp as TrendingUpIcon,
  Assignment as TaskIcon,
  Flag as GoalIcon,
  Schedule as ScheduleIcon,
} from '@mui/icons-material';

// ============================================================================
// DASHBOARD COMPONENT
// ============================================================================

const Dashboard: React.FC = () => {
  const theme = useTheme();

  // Mock data for demonstration
  const stats = [
    {
      title: 'Active Goals',
      value: '12',
      change: '+2 this week',
      icon: <GoalIcon />,
      color: theme.palette.primary,
    },
    {
      title: 'Pending Tasks',
      value: '28',
      change: '-5 from yesterday',
      icon: <TaskIcon />,
      color: theme.palette.warning,
    },
    {
      title: 'Completed Today',
      value: '8',
      change: '+3 vs average',
      icon: <TrendingUpIcon />,
      color: theme.palette.success,
    },
    {
      title: 'Overdue Items',
      value: '3',
      change: '-1 from yesterday',
      icon: <ScheduleIcon />,
      color: theme.palette.error,
    },
  ];

  return (
    <Box>
      {/* Page Header */}
      <Box sx={{ mb: 4 }}>
        <Typography variant="h4" gutterBottom fontWeight="bold">
          Welcome back! 👋
        </Typography>
        <Typography variant="subtitle1" color="textSecondary">
          Here's what's happening with your tasks and goals today.
        </Typography>
      </Box>

      {/* Stats Cards */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        {stats.map((stat, index) => (
          <Grid item xs={12} sm={6} md={3} key={index}>
            <Card
              sx={{
                height: '100%',
                position: 'relative',
                overflow: 'visible',
                '&:hover': {
                  transform: 'translateY(-4px)',
                  transition: 'transform 0.2s ease-in-out',
                  boxShadow: theme.shadows[8],
                },
              }}
            >
              <CardContent sx={{ p: 3 }}>
                <Box
                  sx={{
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'space-between',
                    mb: 2,
                  }}
                >
                  <Box
                    sx={{
                      p: 1.5,
                      borderRadius: 2,
                      bgcolor: alpha(stat.color.main, 0.1),
                      color: stat.color.main,
                    }}
                  >
                    {stat.icon}
                  </Box>
                </Box>
                
                <Typography variant="h4" fontWeight="bold" gutterBottom>
                  {stat.value}
                </Typography>
                
                <Typography variant="body2" color="textSecondary" gutterBottom>
                  {stat.title}
                </Typography>
                
                <Typography
                  variant="caption"
                  sx={{
                    color: stat.change.includes('+') 
                      ? theme.palette.success.main 
                      : stat.change.includes('-')
                      ? theme.palette.error.main
                      : theme.palette.text.secondary
                  }}
                >
                  {stat.change}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Content Grid */}
      <Grid container spacing={3}>
        {/* Recent Activity */}
        <Grid item xs={12} md={8}>
          <Card sx={{ height: 400 }}>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                📈 Recent Activity
              </Typography>
              <Box sx={{ mt: 2 }}>
                {[
                  { action: 'Created new goal', item: 'Learn Advanced React Development', time: '2 hours ago' },
                  { action: 'Completed task', item: 'Review project requirements', time: '4 hours ago' },
                  { action: 'Updated goal progress', item: 'Marathon Training', time: '6 hours ago' },
                  { action: 'AI Analysis completed', item: 'Personal Business Launch', time: '1 day ago' },
                  { action: 'Added new task', item: 'Prepare presentation slides', time: '2 days ago' },
                ].map((activity, index) => (
                  <Box
                    key={index}
                    sx={{
                      display: 'flex',
                      justifyContent: 'space-between',
                      alignItems: 'center',
                      py: 1.5,
                      borderBottom: index < 4 ? `1px solid ${alpha(theme.palette.divider, 0.5)}` : 'none',
                    }}
                  >
                    <Box>
                      <Typography variant="body2" fontWeight="medium">
                        {activity.action}
                      </Typography>
                      <Typography variant="caption" color="textSecondary">
                        {activity.item}
                      </Typography>
                    </Box>
                    <Typography variant="caption" color="textSecondary">
                      {activity.time}
                    </Typography>
                  </Box>
                ))}
              </Box>
            </CardContent>
          </Card>
        </Grid>

        {/* Quick Actions */}
        <Grid item xs={12} md={4}>
          <Card sx={{ height: 400 }}>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                ⚡ Quick Actions
              </Typography>
              <Box sx={{ mt: 3, display: 'flex', flexDirection: 'column', gap: 2 }}>
                <Button
                  variant="contained"
                  fullWidth
                  startIcon={<GoalIcon />}
                  onClick={() => window.location.href = '/goals'}
                  sx={{ py: 1.5 }}
                >
                  Create New Goal
                </Button>
                <Button
                  variant="outlined"
                  fullWidth
                  startIcon={<TaskIcon />}
                  onClick={() => window.location.href = '/tasks'}
                  sx={{ py: 1.5 }}
                >
                  Add Task
                </Button>
                <Button
                  variant="outlined"
                  fullWidth
                  startIcon={<TrendingUpIcon />}
                  onClick={() => window.location.href = '/analytics'}
                  sx={{ py: 1.5 }}
                >
                  View Analytics
                </Button>
                <Paper
                  sx={{
                    p: 2,
                    bgcolor: alpha(theme.palette.warning.main, 0.1),
                    border: `1px solid ${alpha(theme.palette.warning.main, 0.2)}`,
                  }}
                >
                  <Typography variant="subtitle2" color="warning.main" gutterBottom>
                    💡 AI Tip of the Day
                  </Typography>
                  <Typography variant="body2" color="textSecondary">
                    Break large goals into smaller, measurable milestones for better tracking and motivation.
                  </Typography>
                </Paper>
              </Box>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
};

export default Dashboard;