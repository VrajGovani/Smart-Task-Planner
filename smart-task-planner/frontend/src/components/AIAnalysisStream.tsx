import React, { useState, useEffect } from 'react';
import { Box, Button, Paper, Typography, CircularProgress } from '@mui/material';

interface AIAnalysisStreamProps {
  goalId: string;
  goalTitle: string;
  goalDescription: string;
  goalCategory: string;
  onClose: () => void;
}

interface StreamMessage {
  type: 'greeting' | 'analysis' | 'priority' | 'priority_insight' | 'timeline' | 'insights_header' | 'insight' | 'actions_header' | 'action' | 'motivation' | 'complete';
  content: string;
}

export const AIAnalysisStream: React.FC<AIAnalysisStreamProps> = ({ 
  goalId, 
  goalTitle, 
  goalDescription, 
  goalCategory, 
  onClose 
}) => {
  const [messages, setMessages] = useState<StreamMessage[]>([]);
  const [isStreaming, setIsStreaming] = useState(false);
  const [isComplete, setIsComplete] = useState(false);

  const startAnalysis = async () => {
    setIsStreaming(true);
    setMessages([]);
    setIsComplete(false);

    try {
      const response = await fetch(`http://localhost:8002/api/goals/${goalId}/ai-analysis-stream`, {
        method: 'GET',
        headers: {
          'Accept': 'text/event-stream',
          'Cache-Control': 'no-cache',
        },
      });

      if (!response.body) {
        throw new Error('No response body');
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder();

      while (true) {
        const { done, value } = await reader.read();
        
        if (done) {
          break;
        }

        const chunk = decoder.decode(value);
        const lines = chunk.split('\n');

        for (const line of lines) {
          if (line.startsWith('data: ')) {
            try {
              const data = JSON.parse(line.slice(6));
              const message: StreamMessage = {
                type: data.type,
                content: data.content
              };
              
              setMessages(prev => [...prev, message]);
              
              if (data.type === 'complete') {
                setIsComplete(true);
                setIsStreaming(false);
              }
            } catch (e) {
              console.error('Error parsing SSE data:', e);
            }
          }
        }
      }
    } catch (error) {
      console.error('Error streaming AI analysis:', error);
      setIsStreaming(false);
    }
  };

  const getMessageStyle = (type: string) => {
    switch (type) {
      case 'greeting':
        return { 
          fontSize: '18px', 
          fontWeight: 'bold', 
          color: '#1976d2',
          marginBottom: '16px'
        };
      case 'analysis':
        return { 
          fontSize: '16px', 
          fontWeight: '600',
          marginBottom: '8px',
          color: '#1a1a1a'
        };
      case 'priority':
        return { 
          fontSize: '15px', 
          fontWeight: '600',
          color: '#f57c00',
          marginBottom: '4px'
        };
      case 'priority_insight':
        return { 
          fontSize: '14px', 
          fontStyle: 'italic',
          color: '#666',
          marginBottom: '12px'
        };
      case 'timeline':
        return { 
          fontSize: '14px', 
          padding: '8px 12px',
          backgroundColor: '#e3f2fd',
          borderRadius: '8px',
          marginBottom: '16px'
        };
      case 'insights_header':
      case 'actions_header':
        return { 
          fontSize: '16px', 
          fontWeight: 'bold',
          color: '#2e7d32',
          marginTop: '16px',
          marginBottom: '8px'
        };
      case 'insight':
      case 'action':
        return { 
          fontSize: '14px', 
          marginBottom: '6px',
          paddingLeft: '16px',
          color: '#333333',
          backgroundColor: '#f8f9fa',
          padding: '8px 12px',
          borderRadius: '4px',
          borderLeft: '3px solid #2e7d32'
        };
      case 'motivation':
        return { 
          fontSize: '15px', 
          fontWeight: '500',
          color: '#9c27b0',
          backgroundColor: '#f3e5f5',
          padding: '12px',
          borderRadius: '8px',
          marginTop: '16px',
          marginBottom: '16px'
        };
      case 'complete':
        return { 
          fontSize: '16px', 
          fontWeight: 'bold',
          color: '#4caf50',
          textAlign: 'center' as const,
          marginTop: '16px'
        };
      default:
        return { 
          fontSize: '14px', 
          marginBottom: '8px',
          color: '#333333'
        };
    }
  };

  return (
    <Paper 
      elevation={3} 
      sx={{ 
        position: 'fixed',
        top: '50%',
        left: '50%',
        transform: 'translate(-50%, -50%)',
        width: '90%',
        maxWidth: '700px',
        maxHeight: '80vh',
        zIndex: 1000,
        backgroundColor: 'white'
      }}
    >
      {/* Header */}
      <Box sx={{ 
        p: 3, 
        borderBottom: '1px solid #ddd',
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center'
      }}>
        <Typography variant="h5" sx={{ fontWeight: 'bold' }}>
          🤖 AI Analysis: {goalTitle}
        </Typography>
        <Button onClick={onClose} variant="outlined" size="small">
          Close
        </Button>
      </Box>

      {/* Content */}
      <Box sx={{ 
        p: 3, 
        maxHeight: '60vh', 
        overflowY: 'auto',
        backgroundColor: '#ffffff',
        color: '#333333'
      }}>
        {!isStreaming && messages.length === 0 && (
          <Box sx={{ textAlign: 'center', py: 4 }}>
            <Typography variant="h6" sx={{ mb: 2, color: '#666' }}>
              Ready for Real-time AI Analysis!
            </Typography>
            <Typography sx={{ mb: 3, color: '#888' }}>
              Get personalized insights, timeline analysis, and actionable recommendations 
              powered by advanced AI - just like GitHub Copilot but for your goals!
            </Typography>
            <Button 
              variant="contained" 
              size="large"
              onClick={startAnalysis}
              sx={{ 
                backgroundColor: '#1976d2',
                '&:hover': { backgroundColor: '#1565c0' }
              }}
            >
              🚀 Start AI Analysis
            </Button>
          </Box>
        )}

        {isStreaming && (
          <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
            <CircularProgress size={20} sx={{ mr: 2 }} />
            <Typography sx={{ color: '#1976d2', fontWeight: '500' }}>
              AI is analyzing your goal in real-time...
            </Typography>
          </Box>
        )}

        {/* Stream Messages */}
        <Box>
          {messages.map((message, index) => (
            <Box 
              key={index} 
              sx={getMessageStyle(message.type)}
              dangerouslySetInnerHTML={{ 
                __html: message.content.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>') 
              }}
            />
          ))}
        </Box>

        {isComplete && (
          <Box sx={{ textAlign: 'center', mt: 3 }}>
            <Button 
              variant="outlined" 
              onClick={startAnalysis}
              sx={{ mr: 2 }}
            >
              🔄 Analyze Again
            </Button>
            <Button 
              variant="contained" 
              onClick={onClose}
              sx={{ backgroundColor: '#4caf50' }}
            >
              ✅ Got It!
            </Button>
          </Box>
        )}
      </Box>

      {/* Backdrop */}
      <Box 
        sx={{
          position: 'fixed',
          top: 0,
          left: 0,
          right: 0,
          bottom: 0,
          backgroundColor: 'rgba(0, 0, 0, 0.5)',
          zIndex: -1
        }}
        onClick={onClose}
      />
    </Paper>
  );
};

export default AIAnalysisStream;