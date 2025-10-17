import sqlite3
import sys

# Get the title from command line argument, or use 'personal' as default
title = sys.argv[1] if len(sys.argv) > 1 else 'personal'

# Connect to the database
conn = sqlite3.connect('smart_planner.db')
cursor = conn.cursor()

# Query for goals with the specified title
cursor.execute('SELECT * FROM goals WHERE title = ?', (title,))
rows = cursor.fetchall()

if rows:
    print(f"\n✅ Found {len(rows)} goal(s) with title '{title}':\n")
    print("=" * 80)
    
    for row in rows:
        print(f"""
ID:          {row[0]}
Title:       {row[1]}
Description: {row[2]}
Category:    {row[3]}
Priority:    {row[4]}
Progress:    {row[5]}%
Status:      {row[6]}
Due Date:    {row[7]}
Created:     {row[8] if len(row) > 8 else 'N/A'}
Updated:     {row[9] if len(row) > 9 else 'N/A'}
""")
        print("=" * 80)
else:
    print(f"\n❌ No goals found with title '{title}'")
    
    # Show all available titles
    cursor.execute('SELECT DISTINCT title FROM goals')
    all_titles = cursor.fetchall()
    if all_titles:
        print("\n📋 Available goal titles:")
        for t in all_titles:
            print(f"   • {t[0]}")

conn.close()
