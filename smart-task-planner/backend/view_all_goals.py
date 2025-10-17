import sqlite3
import json

# Connect to the database
conn = sqlite3.connect('smart_planner.db')
cursor = conn.cursor()

# Get all goals
cursor.execute('SELECT * FROM goals')
rows = cursor.fetchall()

if rows:
    print(f"\n✅ Found {len(rows)} goal(s) in the database:\n")
    print("=" * 100)
    
    for i, row in enumerate(rows, 1):
        print(f"\n🎯 GOAL #{i}")
        print("-" * 100)
        print(f"📝 ID:               {row[0]}")
        print(f"📌 TITLE/NAME:       {row[1]}")
        print(f"📄 DESCRIPTION:      {row[2]}")
        print(f"🏷️  CATEGORY:         {row[3]}")
        print(f"⭐ PRIORITY:         {row[4]}")
        print(f"📊 PROGRESS:         {row[5]}%")
        print(f"✅ STATUS:           {row[6]}")
        print(f"📅 DUE DATE:         {row[7]}")
        
        # Parse AI recommendations if available
        if row[8]:
            try:
                ai_recs = json.loads(row[8])
                if ai_recs:
                    print(f"🤖 AI RECOMMENDATIONS:")
                    for rec in ai_recs:
                        print(f"   • {rec}")
            except:
                pass
        
        if len(row) > 9:
            print(f"📆 CREATED:          {row[9]}")
        if len(row) > 10:
            print(f"🔄 UPDATED:          {row[10]}")
        
        print("-" * 100)
    
    print("\n" + "=" * 100)
else:
    print("\n❌ No goals found in the database")
    print("\n💡 To create a goal, use the API at http://127.0.0.1:8002/docs")

# Show database schema
print(f"\n📊 Database Location: {conn.execute('PRAGMA database_list').fetchone()[2]}")
cursor.execute("PRAGMA table_info(goals)")
columns = cursor.fetchall()
print(f"\n📋 Goals Table Structure:")
for col in columns:
    print(f"   • {col[1]} ({col[2]})")

conn.close()
