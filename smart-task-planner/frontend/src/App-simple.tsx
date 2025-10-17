import React, { useState } from 'react';
import { ThemeProvider, CssBaseline, Box, Typography, Button, Container, Card, CardContent } from '@mui/material';

// Theme and styling
import { lightTheme, darkTheme } from './theme';

// ============================================================================
// MAIN APP COMPONENT
// ============================================================================

const App: React.FC = () => {
  // Theme state management
  const [isDarkMode, setIsDarkMode] = useState(false);

  // Hide initial loading screen when React app loads
  React.useEffect(() => {
    const loader = document.getElementById('initial-loader');
    if (loader) {
      loader.style.display = 'none';
    }
    // Add class to body to indicate app is loaded
    document.body.classList.add('app-loaded');
  }, []);

  const currentTheme = isDarkMode ? darkTheme : lightTheme;

  const toggleTheme = () => {
    setIsDarkMode(!isDarkMode);
  };

  return (
    <ThemeProvider theme={currentTheme}>
      <CssBaseline />
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Box sx={{ textAlign: 'center', mb: 4 }}>
          <Typography variant="h2" component="h1" gutterBottom>
            🎯 Smart Task Planner
          </Typography>
          <Typography variant="h5" color="textSecondary" gutterBottom>
            AI-Powered Task Management System
          </Typography>
          <Button 
            variant="contained" 
            size="large" 
            onClick={toggleTheme}
            sx={{ mt: 2 }}
          >
            Switch to {isDarkMode ? 'Light' : 'Dark'} Mode
          </Button>
        </Box>

        <Card sx={{ mb: 4 }}>
          <CardContent>
            <Typography variant="h4" gutterBottom>
              ✅ App Successfully Loaded!
            </Typography>
            <Typography variant="body1" paragraph>
              Great! Your React application is now working properly. The loading screen has been replaced with this functional interface.
            </Typography>
            <Typography variant="body2" color="textSecondary">
              Next steps: We can now add the full navigation, goals management, and task features.
            </Typography>
          </CardContent>
        </Card>

        <Box sx={{ display: 'grid', gap: 2, gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))' }}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>🎯 Goals Management</Typography>
              <Typography variant="body2">Create and track your goals with AI assistance</Typography>
            </CardContent>
          </Card>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>✅ Task Planning</Typography>
              <Typography variant="body2">Organize tasks with intelligent scheduling</Typography>
            </CardContent>
          </Card>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>📊 Analytics</Typography>
              <Typography variant="body2">Track productivity and progress insights</Typography>
            </CardContent>
          </Card>
        </Box>
      </Container>
    </ThemeProvider>
  );
};

export default App;