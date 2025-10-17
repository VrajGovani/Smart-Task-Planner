import sqlite3
import json

# Connect to the database
conn = sqlite3.connect('smart_planner.db')
cursor = conn.cursor()

print("\n" + "="*80)
print("CHECKING TASKS AND CALCULATING GOAL PROGRESS")
print("="*80)

# Get all goals
cursor.execute('SELECT id, title FROM goals')
goals = cursor.fetchall()

for goal_id, goal_title in goals:
    # Count total and completed tasks for this goal
    cursor.execute('SELECT COUNT(*) FROM tasks WHERE goal_id = ?', (goal_id,))
    total_tasks = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE goal_id = ? AND status = 'completed'", (goal_id,))
    completed_tasks = cursor.fetchone()[0]
    
    # Calculate progress
    if total_tasks > 0:
        progress = int((completed_tasks / total_tasks) * 100)
    else:
        progress = 0
    
    # Update goal progress
    cursor.execute('UPDATE goals SET progress = ?, updated_at = datetime("now") WHERE id = ?', (progress, goal_id))
    
    print(f"\n🎯 Goal: {goal_title}")
    print(f"   Total Tasks: {total_tasks}")
    print(f"   Completed Tasks: {completed_tasks}")
    print(f"   Progress: {progress}%")
    
    # Show tasks for this goal
    if total_tasks > 0:
        cursor.execute('SELECT title, status FROM tasks WHERE goal_id = ?', (goal_id,))
        tasks = cursor.fetchall()
        print(f"   Tasks:")
        for task_title, task_status in tasks:
            status_icon = "✅" if task_status == "completed" else "⏳"
            print(f"      {status_icon} {task_title} ({task_status})")

conn.commit()
print("\n" + "="*80)
print("✅ Progress calculation complete!")
print("="*80)

# Show updated goals
cursor.execute('SELECT title, progress FROM goals')
updated_goals = cursor.fetchall()
print("\n📊 Updated Goal Progress:")
for title, prog in updated_goals:
    print(f"   • {title}: {prog}%")

conn.close()
