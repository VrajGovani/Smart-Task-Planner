/**
 * Main App Component
 * 
 * Root component with routing, theme provider, and layout structure
 * for the Smart Task Planner application
 */

import React, { useState } from 'react';
import { ThemeProvider, CssBaseline, Box, Typography, Button, Container } from '@mui/material';

// Theme and styling
import { lightTheme, darkTheme } from './theme';

// ============================================================================
// QUERY CLIENT CONFIGURATION
// ============================================================================

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: 2,
      refetchOnWindowFocus: false,
      staleTime: 5 * 60 * 1000, // 5 minutes
    },
    mutations: {
      retry: 1,
    },
  },
});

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
  }, []);

  const currentTheme = isDarkMode ? darkTheme : lightTheme;

  const toggleTheme = () => {
    setIsDarkMode(!isDarkMode);
  };

  return (
    <QueryClientProvider client={queryClient}>
      <ThemeProvider theme={currentTheme}>
        <CssBaseline />
        <Router>
          <Box sx={{ display: 'flex', minHeight: '100vh' }}>
            <Routes>
              <Route 
                path="/" 
                element={
                  <Layout 
                    isDarkMode={isDarkMode} 
                    toggleTheme={toggleTheme} 
                  />
                } 
              >
                {/* Main Routes */}
                <Route index element={<Navigate to="/dashboard" replace />} />
                <Route path="dashboard" element={<Dashboard />} />
                <Route path="goals" element={<Goals />} />
                <Route path="tasks" element={<Tasks />} />
                <Route path="analytics" element={<Analytics />} />
                <Route path="settings" element={<Settings />} />
                
                {/* 404 Route */}
                <Route path="*" element={<NotFound />} />
              </Route>
            </Routes>
          </Box>
        </Router>

      </ThemeProvider>
    </QueryClientProvider>
  );
};

export default App;