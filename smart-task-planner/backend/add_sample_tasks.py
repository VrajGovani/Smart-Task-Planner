import sqlite3
import uuid
from datetime import datetime

# Connect to the database
conn = sqlite3.connect('smart_planner.db')
cursor = conn.cursor()

# Get the Health goal ID
cursor.execute("SELECT id, title FROM goals WHERE title = 'Health'")
health_goal = cursor.fetchone()

if health_goal:
    goal_id = health_goal[0]
    goal_title = health_goal[1]
    
    print(f"\n🎯 Adding tasks to goal: {goal_title}")
    print("="*80)
    
    # Sample tasks for Health goal
    tasks = [
        ("Morning run 5km", "Run 5 kilometers in the morning", "high", "2025-10-16"),
        ("Drink 8 glasses of water", "Stay hydrated throughout the day", "medium", "2025-10-15"),
        ("30 min stretching", "Do stretching exercises for flexibility", "medium", "2025-10-15"),
        ("Track calories", "Log food intake in fitness app", "low", "2025-10-15"),
        ("Evening walk", "Take a 20-minute walk after dinner", "low", "2025-10-16"),
    ]
    
    for task_title, task_desc, priority, due_date in tasks:
        task_id = str(uuid.uuid4())
        now = datetime.now().isoformat()
        
        cursor.execute('''
            INSERT INTO tasks (id, title, description, priority, status, due_date, goal_id, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (task_id, task_title, task_desc, priority, 'todo', due_date, goal_id, now, now))
        
        print(f"✅ Created task: {task_title}")
    
    # Mark some tasks as completed to show progress
    print("\n📝 Marking some tasks as completed...")
    cursor.execute("UPDATE tasks SET status = 'completed' WHERE title = 'Drink 8 glasses of water' AND goal_id = ?", (goal_id,))
    cursor.execute("UPDATE tasks SET status = 'completed' WHERE title = 'Track calories' AND goal_id = ?", (goal_id,))
    
    conn.commit()
    
    # Calculate progress
    cursor.execute('SELECT COUNT(*) FROM tasks WHERE goal_id = ?', (goal_id,))
    total_tasks = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE goal_id = ? AND status = 'completed'", (goal_id,))
    completed_tasks = cursor.fetchone()[0]
    
    progress = int((completed_tasks / total_tasks) * 100) if total_tasks > 0 else 0
    
    # Update goal progress
    cursor.execute('UPDATE goals SET progress = ?, updated_at = ? WHERE id = ?', 
                   (progress, datetime.now().isoformat(), goal_id))
    conn.commit()
    
    print(f"\n📊 Goal Progress Updated:")
    print(f"   Total Tasks: {total_tasks}")
    print(f"   Completed: {completed_tasks}")
    print(f"   Progress: {progress}%")
    print("="*80)
    
else:
    print("❌ Health goal not found!")

conn.close()
print("\n✅ Done! Refresh your frontend to see the updated progress!")
