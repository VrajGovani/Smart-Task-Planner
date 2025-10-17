import sqlite3
import uuid
from datetime import datetime

# Connect to the database
conn = sqlite3.connect('smart_planner.db')
cursor = conn.cursor()

# Get the madhur goal ID
cursor.execute("SELECT id, title FROM goals WHERE title = 'madhur'")
goal = cursor.fetchone()

if goal:
    goal_id = goal[0]
    goal_title = goal[1]
    
    print(f"\n🎯 Adding tasks to goal: {goal_title}")
    print("="*80)
    
    # Sample tasks for bathing goal
    tasks = [
        ("Prepare bathing supplies", "Get towel, soap, shampoo, and clean clothes", "medium", "2025-10-15", "todo"),
        ("Heat water", "Prepare warm water for bathing", "high", "2025-10-15", "todo"),
        ("Take shower/bath", "Complete the bathing process", "high", "2025-10-15", "todo"),
        ("Dry off and get dressed", "Dry yourself and put on clean clothes", "medium", "2025-10-15", "todo"),
        ("Clean bathroom", "Tidy up the bathroom after use", "low", "2025-10-15", "todo"),
    ]
    
    for task_title, task_desc, priority, due_date, status in tasks:
        task_id = str(uuid.uuid4())
        now = datetime.now().isoformat()
        
        cursor.execute('''
            INSERT INTO tasks (id, title, description, priority, status, due_date, goal_id, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (task_id, task_title, task_desc, priority, status, due_date, goal_id, now, now))
        
        print(f"✅ Created task: {task_title}")
    
    # Mark first 2 tasks as completed to show progress
    print("\n📝 Marking first 2 tasks as completed...")
    cursor.execute("UPDATE tasks SET status = 'completed' WHERE title = 'Prepare bathing supplies' AND goal_id = ?", (goal_id,))
    cursor.execute("UPDATE tasks SET status = 'completed' WHERE title = 'Heat water' AND goal_id = ?", (goal_id,))
    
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
    
    print("\n✅ Done! Your 'madhur' goal now shows progress!")
    print("\n🎯 To complete the goal:")
    print("   1. Go to http://localhost:3000/tasks")
    print("   2. Find the remaining tasks for 'madhur'")
    print("   3. Click the checkboxes to mark them complete")
    print("   4. Progress will update automatically!")
    
else:
    print("❌ 'madhur' goal not found!")

conn.close()
