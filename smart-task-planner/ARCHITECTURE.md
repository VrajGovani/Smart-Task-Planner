# Smart Task Planner - Technical Architecture

## 🏛️ System Design Overview

### Architecture Patterns
- **Clean Architecture**: Separation of concerns with clear boundaries
- **Domain-Driven Design**: Business logic at the core
- **CQRS Pattern**: Command-Query Responsibility Segregation
- **Event-Driven Architecture**: Async processing for AI operations

### Service Layer Structure
```
├── Core Domain
│   ├── Entities (Goal, Task, Dependency)
│   ├── Value Objects (Timeline, Priority, Status)
│   └── Domain Services (TaskAnalyzer, TimelineOptimizer)
├── Application Layer
│   ├── Use Cases (CreateGoal, GenerateTasks, OptimizeSchedule)
│   ├── DTOs (Request/Response models)
│   └── Interfaces (Repository, AI Service contracts)
├── Infrastructure Layer
│   ├── Database (SQLAlchemy models, repositories)
│   ├── External APIs (OpenAI integration)
│   └── Configuration (Settings, dependency injection)
└── Presentation Layer
    ├── API Controllers (FastAPI endpoints)
    ├── Middleware (Auth, CORS, error handling)
    └── Serializers (Pydantic models)
```

## 🤖 AI Integration Strategy

### Multi-Model Approach
1. **GPT-4 Turbo**: Primary reasoning and task generation
2. **Claude-3**: Secondary validation and refinement
3. **Custom Fine-tuning**: Domain-specific optimizations

### Prompt Engineering Framework
```python
class PromptTemplate:
    def __init__(self, template: str, variables: List[str]):
        self.template = template
        self.variables = variables
    
    def format(self, **kwargs) -> str:
        return self.template.format(**kwargs)

# Example: Goal Analysis Prompt
GOAL_ANALYSIS = PromptTemplate(
    template="""
    As an expert project manager, analyze this goal: "{goal}"
    
    Context:
    - Deadline: {deadline}
    - Complexity: {complexity}
    - Resources: {resources}
    
    Provide structured analysis:
    1. SMART criteria evaluation
    2. Task breakdown (8-12 items)
    3. Dependency mapping
    4. Risk assessment
    5. Timeline estimation
    
    Response format: JSON with clear hierarchies
    """,
    variables=["goal", "deadline", "complexity", "resources"]
)
```

### AI Processing Pipeline
```
Goal Input → Context Analysis → Task Generation → Dependency Mapping → Timeline Optimization → Risk Assessment → Final Plan
```

## 📊 Database Design

### Entity Relationship Model
```sql
-- Core Entities
CREATE TABLE goals (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    description TEXT,
    target_date TIMESTAMP,
    complexity_level INTEGER CHECK (complexity_level BETWEEN 1 AND 10),
    status goal_status DEFAULT 'draft',
    ai_analysis JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE tasks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    goal_id UUID REFERENCES goals(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    estimated_hours DECIMAL(5,2),
    actual_hours DECIMAL(5,2),
    start_date TIMESTAMP,
    end_date TIMESTAMP,
    deadline TIMESTAMP,
    priority priority_level DEFAULT 'medium',
    status task_status DEFAULT 'not_started',
    completion_percentage INTEGER DEFAULT 0,
    ai_generated BOOLEAN DEFAULT false,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE task_dependencies (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    predecessor_id UUID REFERENCES tasks(id) ON DELETE CASCADE,
    successor_id UUID REFERENCES tasks(id) ON DELETE CASCADE,
    dependency_type dependency_type DEFAULT 'finish_to_start',
    lag_days INTEGER DEFAULT 0,
    is_critical BOOLEAN DEFAULT false,
    UNIQUE(predecessor_id, successor_id)
);

-- Audit and Analytics
CREATE TABLE task_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    task_id UUID REFERENCES tasks(id) ON DELETE CASCADE,
    field_name VARCHAR(50),
    old_value TEXT,
    new_value TEXT,
    changed_by UUID,
    changed_at TIMESTAMP DEFAULT NOW()
);

-- Custom Types
CREATE TYPE goal_status AS ENUM ('draft', 'active', 'on_hold', 'completed', 'cancelled');
CREATE TYPE task_status AS ENUM ('not_started', 'in_progress', 'blocked', 'completed', 'cancelled');
CREATE TYPE priority_level AS ENUM ('low', 'medium', 'high', 'critical');
CREATE TYPE dependency_type AS ENUM ('finish_to_start', 'start_to_start', 'finish_to_finish', 'start_to_finish');
```

### Indexing Strategy
```sql
-- Performance indexes
CREATE INDEX idx_goals_status_date ON goals(status, target_date);
CREATE INDEX idx_tasks_goal_status ON tasks(goal_id, status);
CREATE INDEX idx_tasks_deadline ON tasks(deadline) WHERE status != 'completed';
CREATE INDEX idx_dependencies_predecessor ON task_dependencies(predecessor_id);
CREATE INDEX idx_dependencies_successor ON task_dependencies(successor_id);

-- Full-text search
CREATE INDEX idx_goals_search ON goals USING gin(to_tsvector('english', title || ' ' || description));
CREATE INDEX idx_tasks_search ON tasks USING gin(to_tsvector('english', title || ' ' || description));
```

## 🔌 API Design Specifications

### RESTful Endpoints with OpenAPI
```python
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

app = FastAPI(
    title="Smart Task Planner API",
    description="AI-powered task management and timeline generation",
    version="1.0.0"
)

# Request/Response Models
class GoalCreateRequest(BaseModel):
    title: str = Field(..., min_length=5, max_length=255)
    description: Optional[str] = Field(None, max_length=2000)
    target_date: Optional[datetime] = None
    complexity_level: int = Field(5, ge=1, le=10)

class TaskResponse(BaseModel):
    id: str
    title: str
    description: Optional[str]
    estimated_hours: Optional[float]
    start_date: Optional[datetime]
    end_date: Optional[datetime]
    deadline: Optional[datetime]
    priority: str
    status: str
    completion_percentage: int
    dependencies: List[str] = []

class GoalResponse(BaseModel):
    id: str
    title: str
    description: Optional[str]
    target_date: Optional[datetime]
    status: str
    progress_percentage: int
    tasks: List[TaskResponse] = []
    timeline_chart: dict
    risk_analysis: dict

# API Endpoints
@app.post("/api/goals", response_model=GoalResponse)
async def create_goal(
    goal: GoalCreateRequest,
    ai_service: AIService = Depends(get_ai_service)
):
    """Create a new goal with AI-powered task breakdown"""
    pass

@app.get("/api/goals/{goal_id}/timeline", response_model=dict)
async def get_timeline_data(goal_id: str):
    """Get Gantt chart data for goal visualization"""
    pass

@app.post("/api/ai/optimize-schedule/{goal_id}")
async def optimize_schedule(goal_id: str):
    """AI-powered schedule optimization"""
    pass
```

### WebSocket Integration for Real-time Updates
```python
from fastapi import WebSocket
import asyncio

@app.websocket("/ws/goals/{goal_id}")
async def goal_websocket(websocket: WebSocket, goal_id: str):
    await websocket.accept()
    
    # Real-time progress updates
    async for update in task_progress_stream(goal_id):
        await websocket.send_json({
            "type": "progress_update",
            "task_id": update.task_id,
            "progress": update.completion_percentage,
            "timestamp": update.timestamp.isoformat()
        })
```

## 🎨 Frontend Architecture

### Component Hierarchy
```
App
├── Layout
│   ├── Header (Navigation, User Profile)
│   ├── Sidebar (Goal Navigation, Filters)
│   └── Footer
├── Pages
│   ├── Dashboard (Overview, Recent Goals)
│   ├── GoalDetail (Tasks, Timeline, Analytics)
│   ├── GoalCreate (AI-Assisted Goal Input)
│   └── Settings (Preferences, Integrations)
└── Components
    ├── GoalCard (Goal Summary, Progress)
    ├── TaskList (Drag-drop, Filtering)
    ├── GanttChart (Interactive Timeline)
    ├── AIInsights (Recommendations, Risks)
    └── ProgressTracker (Visual Indicators)
```

### State Management with Zustand
```typescript
interface AppState {
  goals: Goal[];
  currentGoal: Goal | null;
  tasks: Task[];
  dependencies: Dependency[];
  isLoading: boolean;
  
  // Actions
  createGoal: (goal: CreateGoalRequest) => Promise<void>;
  updateTask: (taskId: string, updates: Partial<Task>) => Promise<void>;
  optimizeSchedule: (goalId: string) => Promise<void>;
  exportGoal: (goalId: string, format: 'pdf' | 'csv') => Promise<void>;
}
```

## 🔧 Development Workflow

### Environment Setup
```yaml
# docker-compose.yml
version: '3.8'
services:
  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: smart_planner
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: secure_password
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql://admin:secure_password@postgres:5432/smart_planner
      OPENAI_API_KEY: ${OPENAI_API_KEY}
    depends_on:
      - postgres
      - redis

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      REACT_APP_API_URL: http://localhost:8000
    depends_on:
      - backend

volumes:
  postgres_data:
```