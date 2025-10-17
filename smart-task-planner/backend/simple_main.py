"""
Smart Task Planner - Simplified Backend for Demo
SQLite version for immediate testing without Docker
"""
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import sqlite3
import uuid
from datetime import datetime, date
import json
import asyncio
import os

# Initialize FastAPI app
app = FastAPI(title="Smart Task Planner API", version="1.0.0")

# Enable CORS for frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database setup
DATABASE_PATH = "smart_task_planner.db"

def init_database():
    """Initialize SQLite database with tables"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Create goals table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS goals (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            progress INTEGER DEFAULT 0,
            status TEXT DEFAULT 'active',
            due_date TEXT,
            ai_analysis TEXT,
            ai_recommendations TEXT,
            estimated_completion_date TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create tasks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id TEXT PRIMARY KEY,
            goal_id TEXT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT NOT NULL,
            status TEXT DEFAULT 'todo',
            due_date TEXT,
            estimated_duration INTEGER,
            optimal_start_time TEXT,
            completion_date TEXT,
            ai_generated INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (goal_id) REFERENCES goals (id)
        )
    """)
    
    conn.commit()
    conn.close()

# Pydantic models
class GoalCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    category: str = "personal"
    priority: str = "medium"
    due_date: str

class GoalUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    progress: Optional[int] = None
    status: Optional[str] = None

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    priority: str = "medium"
    due_date: str
    goal_id: Optional[str] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None

# AI Service (Mock for demonstration)
class AIService:
    """Mock AI service that simulates GPT-4 and Claude responses"""
    
    async def analyze_goal(self, goal_data: dict) -> dict:
        """Simulate AI goal analysis"""
        await asyncio.sleep(1)  # Simulate API call
        
        goal_analysis = {
            "difficulty_assessment": "Medium",
            "estimated_completion_days": 30,
            "success_probability": "85%",
            "complexity_score": 7,
            "feasibility": "High"
        }
        
        recommendations = [
            f"Break down '{goal_data['title']}' into weekly milestones",
            f"Allocate 1-2 hours daily for {goal_data['category']} goals",
            "Set up accountability check-ins every week",
            "Create a reward system for completing milestones",
            "Consider potential obstacles and prepare solutions"
        ]
        
        return {
            "analysis": goal_analysis,
            "recommendations": recommendations,
            "optimized_timeline": {
                "phase_1": "Research and planning (Days 1-7)",
                "phase_2": "Core implementation (Days 8-21)", 
                "phase_3": "Testing and refinement (Days 22-30)"
            }
        }

ai_service = AIService()

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# API Endpoints
@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    init_database()
    print("🚀 Smart Task Planner API started!")
    print("🗄️ SQLite database initialized")
    print("🤖 AI service ready")
    print("🌐 Server running on http://localhost:8000")

@app.get("/")
async def root():
    return {
        "message": "Smart Task Planner API",
        "version": "1.0.0",
        "status": "running",
        "features": ["AI-powered goal analysis", "Smart task scheduling", "Data persistence"]
    }

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "database": "connected", "ai": "ready"}

# Goals endpoints
@app.get("/api/goals")
async def get_goals():
    """Get all goals"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM goals ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    
    goals = []
    for row in rows:
        goal = dict(row)
        if goal['ai_recommendations']:
            goal['ai_recommendations'] = json.loads(goal['ai_recommendations'])
        else:
            goal['ai_recommendations'] = []
        goals.append(goal)
    
    return goals

@app.post("/api/goals")
async def create_goal(goal: GoalCreate):
    """Create a new goal"""
    goal_id = str(uuid.uuid4())
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO goals (id, title, description, category, priority, due_date)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (goal_id, goal.title, goal.description, goal.category, goal.priority, goal.due_date))
    conn.commit()
    conn.close()
    
    return {"id": goal_id, "message": "Goal created successfully", "ai_analysis_available": True}

@app.put("/api/goals/{goal_id}")
async def update_goal(goal_id: str, goal: GoalUpdate):
    """Update a goal"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Build dynamic update query
    updates = []
    values = []
    
    if goal.title is not None:
        updates.append("title = ?")
        values.append(goal.title)
    if goal.description is not None:
        updates.append("description = ?")
        values.append(goal.description)
    if goal.progress is not None:
        updates.append("progress = ?")
        values.append(goal.progress)
    if goal.status is not None:
        updates.append("status = ?")
        values.append(goal.status)
    
    if updates:
        updates.append("updated_at = CURRENT_TIMESTAMP")
        values.append(goal_id)
        
        query = f"UPDATE goals SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(query, values)
        conn.commit()
    
    conn.close()
    return {"message": "Goal updated successfully"}

@app.delete("/api/goals/{goal_id}")
async def delete_goal(goal_id: str):
    """Delete a goal"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM goals WHERE id = ?", (goal_id,))
    cursor.execute("DELETE FROM tasks WHERE goal_id = ?", (goal_id,))
    conn.commit()
    conn.close()
    
    return {"message": "Goal deleted successfully"}

@app.post("/api/goals/{goal_id}/ai-analysis")
async def get_ai_goal_analysis(goal_id: str):
    """Get AI analysis for a goal"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM goals WHERE id = ?", (goal_id,))
    goal_row = cursor.fetchone()
    
    if not goal_row:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    goal_data = dict(goal_row)
    
    # Get AI analysis
    ai_result = await ai_service.analyze_goal(goal_data)
    
    # Update goal with AI analysis
    cursor.execute("""
        UPDATE goals 
        SET ai_analysis = ?, ai_recommendations = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (
        json.dumps(ai_result['analysis']),
        json.dumps(ai_result['recommendations']),
        goal_id
    ))
    conn.commit()
    conn.close()
    
    return {
        "goal_id": goal_id,
        "ai_analysis": ai_result['analysis'],
        "recommendations": ai_result['recommendations'],
        "optimized_timeline": ai_result['optimized_timeline'],
        "message": "AI analysis completed successfully! 🤖"
    }

# Tasks endpoints
@app.get("/api/tasks")
async def get_tasks():
    """Get all tasks"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]

@app.post("/api/tasks")
async def create_task(task: TaskCreate):
    """Create a new task"""
    task_id = str(uuid.uuid4())
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO tasks (id, title, description, priority, due_date, goal_id)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (task_id, task.title, task.description, task.priority, task.due_date, task.goal_id))
    conn.commit()
    conn.close()
    
    return {"id": task_id, "message": "Task created successfully"}

@app.put("/api/tasks/{task_id}")
async def update_task(task_id: str, task: TaskUpdate):
    """Update a task"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Build dynamic update query
    updates = []
    values = []
    
    if task.title is not None:
        updates.append("title = ?")
        values.append(task.title)
    if task.description is not None:
        updates.append("description = ?")
        values.append(task.description)
    if task.status is not None:
        updates.append("status = ?")
        values.append(task.status)
        if task.status == "completed":
            updates.append("completion_date = CURRENT_TIMESTAMP")
    if task.priority is not None:
        updates.append("priority = ?")
        values.append(task.priority)
    
    if updates:
        updates.append("updated_at = CURRENT_TIMESTAMP")
        values.append(task_id)
        
        query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(query, values)
        conn.commit()
    
    conn.close()
    return {"message": "Task updated successfully"}

@app.delete("/api/tasks/{task_id}")
async def delete_task(task_id: str):
    """Delete a task"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    
    return {"message": "Task deleted successfully"}

# Smart scheduling endpoint
@app.post("/api/tasks/optimize-schedule")
async def optimize_task_schedule():
    """AI-powered task scheduling optimization"""
    await asyncio.sleep(1)  # Simulate AI processing
    
    return {
        "optimized_schedule": {
            "today": ["Review urgent tasks", "Complete high-priority items"],
            "this_week": ["Focus on goal milestones", "Prepare for upcoming deadlines"],
            "next_week": ["Start new initiatives", "Review and adjust goals"]
        },
        "recommendations": [
            "Focus on high-priority tasks in the morning",
            "Group similar tasks together for efficiency",
            "Take breaks between complex tasks"
        ],
        "message": "Schedule optimized with AI! 🧠"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)