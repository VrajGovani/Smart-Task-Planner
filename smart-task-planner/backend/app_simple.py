from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import sqlite3
import uuid
from datetime import datetime, date
import json

# Simple FastAPI app
app = FastAPI(title="Smart Task Planner API", version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:3001", "http://127.0.0.1:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class GoalCreate(BaseModel):
    title: str
    description: str = ""
    category: str = "personal"
    priority: str = "medium"
    due_date: str

class Goal(BaseModel):
    id: str
    title: str
    description: str
    category: str
    priority: str
    progress: int
    status: str
    due_date: str
    ai_recommendations: List[str] = []
    created_at: str
    updated_at: str

class TaskCreate(BaseModel):
    title: str
    description: str = ""
    priority: str = "medium"
    due_date: str
    goal_id: Optional[str] = None

class Task(BaseModel):
    id: str
    title: str
    description: str
    priority: str
    status: str
    due_date: str
    goal_id: Optional[str]
    created_at: str
    updated_at: str

# Initialize SQLite database
def init_db():
    conn = sqlite3.connect('smart_planner.db')
    cursor = conn.cursor()
    
    # Create goals table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS goals (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT,
            category TEXT,
            priority TEXT,
            progress INTEGER DEFAULT 0,
            status TEXT DEFAULT 'active',
            due_date TEXT,
            ai_recommendations TEXT,
            created_at TEXT,
            updated_at TEXT
        )
    ''')
    
    # Create tasks table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT,
            status TEXT DEFAULT 'todo',
            due_date TEXT,
            goal_id TEXT,
            created_at TEXT,
            updated_at TEXT
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized successfully!")

# Initialize database on startup
init_db()

# API Endpoints
@app.get("/")
async def root():
    return {"message": "🎯 Smart Task Planner API is running!", "status": "connected"}

@app.get("/api/goals", response_model=List[Goal])
async def get_goals():
    conn = sqlite3.connect('smart_planner.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM goals ORDER BY created_at DESC')
    rows = cursor.fetchall()
    conn.close()
    
    goals = []
    for row in rows:
        ai_recs = json.loads(row[8]) if row[8] else []
        goals.append(Goal(
            id=row[0],
            title=row[1],
            description=row[2],
            category=row[3],
            priority=row[4],
            progress=row[5],
            status=row[6],
            due_date=row[7],
            ai_recommendations=ai_recs,
            created_at=row[9],
            updated_at=row[10]
        ))
    return goals

@app.post("/api/goals", response_model=Goal)
async def create_goal(goal: GoalCreate):
    goal_id = str(uuid.uuid4())
    now = datetime.now().isoformat()
    
    conn = sqlite3.connect('smart_planner.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO goals (id, title, description, category, priority, progress, status, due_date, ai_recommendations, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (goal_id, goal.title, goal.description, goal.category, goal.priority, 0, 'active', goal.due_date, '[]', now, now))
    conn.commit()
    conn.close()
    
    print(f"✅ Goal created: {goal.title}")
    
    return Goal(
        id=goal_id,
        title=goal.title,
        description=goal.description,
        category=goal.category,
        priority=goal.priority,
        progress=0,
        status='active',
        due_date=goal.due_date,
        ai_recommendations=[],
        created_at=now,
        updated_at=now
    )

@app.post("/api/goals/{goal_id}/ai-recommendations")
async def get_ai_recommendations(goal_id: str):
    # Simple AI simulation (you can upgrade this later with real AI)
    ai_recommendations = [
        "🎯 Break this goal into smaller, actionable tasks",
        "📅 Set weekly milestones to track progress",
        "🏆 Consider your past successes with similar goals",
        "⚡ Start with the most impactful task first",
        "🔄 Review and adjust your approach weekly"
    ]
    
    conn = sqlite3.connect('smart_planner.db')
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE goals SET ai_recommendations = ?, updated_at = ?
        WHERE id = ?
    ''', (json.dumps(ai_recommendations), datetime.now().isoformat(), goal_id))
    conn.commit()
    conn.close()
    
    print(f"🤖 AI recommendations generated for goal {goal_id}")
    
    return {"recommendations": ai_recommendations}

@app.get("/api/tasks", response_model=List[Task])
async def get_tasks():
    conn = sqlite3.connect('smart_planner.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM tasks ORDER BY created_at DESC')
    rows = cursor.fetchall()
    conn.close()
    
    tasks = []
    for row in rows:
        tasks.append(Task(
            id=row[0],
            title=row[1],
            description=row[2],
            priority=row[3],
            status=row[4],
            due_date=row[5],
            goal_id=row[6],
            created_at=row[7],
            updated_at=row[8]
        ))
    return tasks

@app.post("/api/tasks", response_model=Task)
async def create_task(task: TaskCreate):
    task_id = str(uuid.uuid4())
    now = datetime.now().isoformat()
    
    conn = sqlite3.connect('smart_planner.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO tasks (id, title, description, priority, status, due_date, goal_id, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (task_id, task.title, task.description, task.priority, 'todo', task.due_date, task.goal_id, now, now))
    conn.commit()
    conn.close()
    
    print(f"✅ Task created: {task.title}")
    
    return Task(
        id=task_id,
        title=task.title,
        description=task.description,
        priority=task.priority,
        status='todo',
        due_date=task.due_date,
        goal_id=task.goal_id,
        created_at=now,
        updated_at=now
    )

@app.put("/api/tasks/{task_id}")
async def update_task(task_id: str, status: str = None):
    if status:
        conn = sqlite3.connect('smart_planner.db')
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE tasks SET status = ?, updated_at = ?
            WHERE id = ?
        ''', (status, datetime.now().isoformat(), task_id))
        conn.commit()
        conn.close()
        print(f"✅ Task {task_id} status updated to {status}")
    
    return {"message": "Task updated successfully"}

@app.delete("/api/goals/{goal_id}")
async def delete_goal(goal_id: str):
    conn = sqlite3.connect('smart_planner.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM goals WHERE id = ?', (goal_id,))
    cursor.execute('DELETE FROM tasks WHERE goal_id = ?', (goal_id,))
    conn.commit()
    conn.close()
    print(f"🗑️ Goal {goal_id} deleted")
    return {"message": "Goal deleted successfully"}

@app.delete("/api/tasks/{task_id}")
async def delete_task(task_id: str):
    conn = sqlite3.connect('smart_planner.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()
    print(f"🗑️ Task {task_id} deleted")
    return {"message": "Task deleted successfully"}

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Smart Task Planner API...")
    print("📊 Database: SQLite (smart_planner.db)")
    print("🔗 API URL: http://localhost:8001")
    print("📖 Docs: http://localhost:8001/docs")
    uvicorn.run(app, host="0.0.0.0", port=8001)