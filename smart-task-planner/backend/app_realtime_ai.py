from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Optional, Iterator
import sqlite3
import uuid
from datetime import datetime, date
import json
import asyncio
import time

# Simple FastAPI app
app = FastAPI(title="Smart Task Planner API", version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:3001", "http://127.0.0.1:3001", "http://localhost:3002", "http://127.0.0.1:3002", "http://localhost:3000", "http://127.0.0.1:3000"],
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

# Real-time AI Analysis Engine (Like GitHub Copilot!)
class AIAnalysisEngine:
    def __init__(self):
        # Context detection keywords
        self.context_keywords = {
            "running": ["running", "run", "marathon", "jog", "jogging", "5k", "10k", "half marathon", "cardio", "pace", "miles", "km"],
            "fitness": ["fitness", "workout", "gym", "exercise", "weight", "muscle", "strength", "training", "crossfit"],
            "learning": ["learn", "study", "course", "book", "skill", "programming", "code", "language", "certification"],
            "business": ["business", "startup", "company", "revenue", "profit", "customers", "product", "sales"],
            "health": ["health", "diet", "weight loss", "nutrition", "meditation", "sleep", "wellness"],
            "creative": ["write", "writing", "art", "music", "creative", "design", "painting", "photography"]
        }
        
        self.analysis_templates = {
            "personal": {
                "greeting": "🎯 Analyzing your personal goal",
                "insights": [
                    "This is a personal development goal - excellent choice for self-improvement!",
                    "Personal goals often require strong self-discipline and consistent daily habits.",
                    "Consider breaking this into smaller weekly milestones for better tracking.",
                    "Personal goals benefit from accountability partners or public commitment."
                ]
            },
            "career": {
                "greeting": "🚀 Analyzing your career goal", 
                "insights": [
                    "Career goals are strategic investments in your professional future!",
                    "This type of goal typically requires networking and skill development.",
                    "Consider what specific skills or certifications you'll need to achieve this.",
                    "Career goals often benefit from mentorship and industry connections."
                ]
            },
            "health": {
                "greeting": "💪 Analyzing your health goal",
                "insights": [
                    "Health goals are foundational - they support everything else you do!",
                    "Consistency is more important than intensity for health goals.",
                    "Consider tracking metrics like energy levels, not just numbers.",
                    "Health goals work best when integrated into your daily routine."
                ]
            },
            "education": {
                "greeting": "📚 Analyzing your education goal",
                "insights": [
                    "Learning goals are investments that compound over time!",
                    "Educational goals benefit from active learning and practical application.",
                    "Consider finding projects where you can apply what you're learning.",
                    "Educational goals work well with spaced repetition and regular review."
                ]
            },
            "finance": {
                "greeting": "💰 Analyzing your financial goal",
                "insights": [
                    "Financial goals require both earning and saving strategies!",
                    "Consider breaking this into monthly savings targets or income milestones.",
                    "Financial goals benefit from automated systems and regular tracking.",
                    "Think about both short-term sacrifices and long-term compound benefits."
                ]
            },
            "business": {
                "greeting": "🏢 Analyzing your business goal",
                "insights": [
                    "Business goals require strategic thinking and execution!",
                    "Consider validating your assumptions with potential customers early.",
                    "Business goals benefit from measurable KPIs and regular pivoting.",
                    "Think about scalable systems and processes from the beginning."
                ]
            }
        }
    
    def detect_goal_context(self, goal_content: str) -> str:
        """Detect what the goal is actually about based on content"""
        for context, keywords in self.context_keywords.items():
            for keyword in keywords:
                if keyword in goal_content:
                    return context
        return ""
    
    def get_context_template(self, context_type: str, goal: Goal):
        """Get specific analysis based on goal content"""
        if context_type == "running":
            return {
                "insights": [
                    f"Running goals like '{goal.title}' require consistent training and gradual progression!",
                    "Focus on building a base of easy miles before increasing intensity or distance.",
                    "Track your progress with metrics like pace, distance, and how you feel during runs.",
                    "Consider following a structured training plan (like Couch to 5K or marathon plans).",
                    "Recovery days are just as important as running days - don't skip them!",
                    "Listen to your body to prevent injuries - pain is different from normal muscle fatigue."
                ],
                "actions": [
                    "Start with a running assessment - how far can you comfortably run now?",
                    "Set weekly mileage goals and increase by no more than 10% each week",
                    "Plan your running schedule (3-4 days per week is great for beginners)",
                    "Invest in proper running shoes and replace them every 300-500 miles",
                    "Track your runs with an app like Strava, Nike Run Club, or Garmin Connect",
                    "Find running routes that are safe, interesting, and match your fitness level"
                ]
            }
        elif context_type == "fitness":
            return {
                "insights": [
                    f"Fitness goals like '{goal.title}' are about building sustainable habits!",
                    "Consistency beats intensity - regular moderate workouts trump sporadic intense ones.",
                    "Progressive overload is key - gradually increase weight, reps, or duration.",
                    "Recovery and nutrition are 50% of your fitness success."
                ],
                "actions": [
                    "Create a weekly workout schedule that fits your lifestyle",
                    "Start with bodyweight exercises if you're new to fitness",
                    "Track your workouts to see progress over time",
                    "Plan your nutrition to support your fitness goals"
                ]
            }
        elif context_type == "learning":
            return {
                "insights": [
                    f"Learning goals like '{goal.title}' require active engagement and practice!",
                    "Spaced repetition and regular review are more effective than cramming.",
                    "Apply what you learn through projects or real-world practice.",
                    "Teaching others is one of the best ways to solidify your own knowledge."
                ],
                "actions": [
                    "Break down the topic into smaller, digestible chunks",
                    "Set up a daily study routine with specific time blocks",
                    "Find practice exercises or projects to apply your learning",
                    "Join communities or find study partners for accountability"
                ]
            }
        else:
            # Fallback to category-based template
            return self.analysis_templates.get(goal.category, self.analysis_templates["personal"])
    
    async def analyze_goal_realtime(self, goal: Goal):
        """Real-time streaming analysis like GitHub Copilot - Context-aware!"""
        
        # SMART CONTEXT ANALYSIS - Analyze actual goal content!
        goal_content = f"{goal.title} {goal.description}".lower()
        context_type = self.detect_goal_context(goal_content)
        
        # Get context-specific template
        if context_type:
            template = self.get_context_template(context_type, goal)
            greeting = f"🎯 Analyzing your {context_type} goal: '{goal.title}'"
        else:
            template = self.analysis_templates.get(goal.category, self.analysis_templates["personal"])
            greeting = template['greeting']
        
        # Stream personalized greeting
        yield f"data: {json.dumps({'type': 'greeting', 'content': greeting})}\n\n"
        await asyncio.sleep(0.5)
        
        # Stream goal analysis
        yield f"data: {json.dumps({'type': 'analysis', 'content': f'**Goal:** {goal.title}'})}\n\n"
        await asyncio.sleep(0.3)
        
        if goal.description:
            yield f"data: {json.dumps({'type': 'analysis', 'content': f'**Description:** {goal.description}'})}\n\n"
            await asyncio.sleep(0.3)
        
        # Stream priority and timeline analysis
        priority_analysis = {
            "low": "This is a low-priority goal - perfect for building momentum without pressure!",
            "medium": "Medium priority gives you flexibility while maintaining focus.",
            "high": "High priority goal - this deserves significant time and attention!",
            "critical": "CRITICAL priority - this goal could be transformative for you!"
        }
        
        yield f"data: {json.dumps({'type': 'priority', 'content': f'**Priority Level:** {goal.priority.upper()}'})}\n\n"
        await asyncio.sleep(0.2)
        
        yield f"data: {json.dumps({'type': 'priority_insight', 'content': priority_analysis.get(goal.priority, priority_analysis['medium'])})}\n\n"
        await asyncio.sleep(0.5)
        
        # Stream timeline analysis
        due_date = datetime.strptime(goal.due_date, "%Y-%m-%d")
        today = datetime.now()
        days_remaining = (due_date - today).days
        
        if days_remaining < 0:
            timeline_msg = f"⚠️ This goal is {abs(days_remaining)} days overdue. Time to reassess or extend the deadline!"
        elif days_remaining == 0:
            timeline_msg = "🔥 This goal is due TODAY! Time for focused action!"
        elif days_remaining <= 7:
            timeline_msg = f"⏰ Only {days_remaining} days left - sprint mode! Break it down into daily actions."
        elif days_remaining <= 30:
            timeline_msg = f"📅 {days_remaining} days remaining - good timeframe for focused effort with weekly milestones."
        else:
            timeline_msg = f"🎯 {days_remaining} days available - excellent time to build consistent daily habits."
        
        yield f"data: {json.dumps({'type': 'timeline', 'content': timeline_msg})}\n\n"
        await asyncio.sleep(0.7)
        
        # Stream personalized insights
        if context_type:
            yield f"data: {json.dumps({'type': 'insights_header', 'content': f'🧠 **Specific {context_type.title()} Insights:**'})}\n\n"
        else:
            yield f"data: {json.dumps({'type': 'insights_header', 'content': '🧠 **AI Insights:**'})}\n\n"
        await asyncio.sleep(0.3)
        
        for i, insight in enumerate(template['insights']):
            yield f"data: {json.dumps({'type': 'insight', 'content': f'{i+1}. {insight}'})}\n\n"
            await asyncio.sleep(0.6)
        
        # Stream action recommendations
        if context_type:
            yield f"data: {json.dumps({'type': 'actions_header', 'content': f'🚀 **{context_type.title()}-Specific Action Plan:**'})}\n\n"
        else:
            yield f"data: {json.dumps({'type': 'actions_header', 'content': '🚀 **Recommended Actions:**'})}\n\n"
        await asyncio.sleep(0.3)
        
        # Use context-specific actions if available, otherwise generate smart actions
        actions = template.get('actions', self.generate_smart_actions(goal))
        for i, action in enumerate(actions):
            yield f"data: {json.dumps({'type': 'action', 'content': f'{i+1}. {action}'})}\n\n"
            await asyncio.sleep(0.5)
        
        # Stream final motivational message
        motivational_messages = [
            f"💪 You've got this! The fact that you're setting goals puts you ahead of 80% of people.",
            f"🎯 Remember: Progress, not perfection. Small daily actions compound into massive results.",
            f"⭐ Your future self will thank you for taking action on '{goal.title}' today!",
            f"🌟 This goal aligns perfectly with your {goal.category} development - stay consistent!"
        ]
        
        final_message = motivational_messages[hash(goal.title) % len(motivational_messages)]
        yield f"data: {json.dumps({'type': 'motivation', 'content': final_message})}\n\n"
        await asyncio.sleep(0.5)
        
        # End stream
        yield f"data: {json.dumps({'type': 'complete', 'content': 'Analysis complete! 🎉'})}\n\n"
    
    def generate_smart_actions(self, goal: Goal) -> List[str]:
        """Generate smart, actionable recommendations"""
        base_actions = [
            f"Define 3 specific milestones for '{goal.title}'",
            f"Schedule daily 30-minute focused work sessions",
            f"Identify potential obstacles and create backup plans",
            f"Find an accountability partner or mentor in this area"
        ]
        
        category_actions = {
            "personal": [
                "Create a morning routine that supports this goal",
                "Track daily habits related to this goal",
                "Celebrate small wins weekly to maintain motivation"
            ],
            "career": [
                "Update your LinkedIn profile to reflect this goal",
                "Network with 2 professionals in this field monthly",
                "Document your progress for performance reviews"
            ],
            "health": [
                "Take baseline measurements (photos, metrics)",
                "Meal prep on Sundays to support this goal",
                "Find a workout buddy or join a community"
            ],
            "education": [
                "Create a study schedule with specific time blocks",
                "Join online communities related to this topic", 
                "Build a portfolio project applying what you learn"
            ],
            "finance": [
                "Set up automatic transfers to support this goal",
                "Track all expenses related to this goal",
                "Review and adjust monthly based on progress"
            ],
            "business": [
                "Validate your idea with 10 potential customers",
                "Create a simple MVP to test the concept",
                "Set up basic analytics to track key metrics"
            ]
        }
        
        specific_actions = category_actions.get(goal.category, category_actions["personal"])
        return base_actions + specific_actions[:2]  # Combine base + 2 specific actions

# Initialize AI engine
ai_engine = AIAnalysisEngine()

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
    return {"message": "🎯 Smart Task Planner API with Real-time AI!", "status": "connected"}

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

@app.get("/api/goals/{goal_id}/ai-analysis-stream")
async def stream_ai_analysis(goal_id: str):
    """Real-time streaming AI analysis like GitHub Copilot!"""
    
    # Get goal from database
    conn = sqlite3.connect('smart_planner.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM goals WHERE id = ?', (goal_id,))
    row = cursor.fetchone()
    conn.close()
    
    if not row:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    # Convert to Goal object
    goal = Goal(
        id=row[0],
        title=row[1],
        description=row[2],
        category=row[3],
        priority=row[4],
        progress=row[5],
        status=row[6],
        due_date=row[7],
        ai_recommendations=json.loads(row[8]) if row[8] else [],
        created_at=row[9],
        updated_at=row[10]
    )
    
    print(f"🤖 Starting real-time AI analysis for goal: {goal.title}")
    
    # Stream the analysis
    return StreamingResponse(
        ai_engine.analyze_goal_realtime(goal),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "Access-Control-Allow-Origin": "*",
        }
    )

@app.post("/api/goals/{goal_id}/ai-recommendations")
async def get_ai_recommendations(goal_id: str):
    # Simple AI simulation (fallback for non-streaming)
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
    
    # Update goal progress if task belongs to a goal
    if task.goal_id:
        update_goal_progress(task.goal_id)
    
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

def update_goal_progress(goal_id: str):
    """Calculate and update goal progress based on completed tasks."""
    conn = sqlite3.connect('smart_planner.db')
    cursor = conn.cursor()
    
    # Count total and completed tasks
    cursor.execute('SELECT COUNT(*) FROM tasks WHERE goal_id = ?', (goal_id,))
    total_tasks = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE goal_id = ? AND status = 'completed'", (goal_id,))
    completed_tasks = cursor.fetchone()[0]
    
    # Calculate progress percentage
    if total_tasks > 0:
        progress = int((completed_tasks / total_tasks) * 100)
    else:
        progress = 0
    
    # Update goal progress
    cursor.execute('UPDATE goals SET progress = ?, updated_at = ? WHERE id = ?', 
                   (progress, datetime.now().isoformat(), goal_id))
    conn.commit()
    conn.close()
    
    print(f"📊 Goal progress updated: {progress}% ({completed_tasks}/{total_tasks} tasks completed)")
    return progress

@app.put("/api/tasks/{task_id}")
async def update_task(task_id: str, status: str = None):
    if status:
        conn = sqlite3.connect('smart_planner.db')
        cursor = conn.cursor()
        
        # Get the goal_id before updating
        cursor.execute('SELECT goal_id FROM tasks WHERE id = ?', (task_id,))
        result = cursor.fetchone()
        goal_id = result[0] if result else None
        
        # Update task status
        cursor.execute('''
            UPDATE tasks SET status = ?, updated_at = ?
            WHERE id = ?
        ''', (status, datetime.now().isoformat(), task_id))
        conn.commit()
        conn.close()
        
        print(f"✅ Task {task_id} status updated to {status}")
        
        # Update goal progress if task belongs to a goal
        if goal_id:
            update_goal_progress(goal_id)
    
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
    print("🚀 Starting Smart Task Planner API with Real-time AI...")
    print("📊 Database: SQLite (smart_planner.db)")
    print("🔗 API URL: http://localhost:8002")
    print("📖 Docs: http://localhost:8002/docs")
    print("🤖 Real-time AI Analysis: Enabled!")
    uvicorn.run(app, host="0.0.0.0", port=8002)