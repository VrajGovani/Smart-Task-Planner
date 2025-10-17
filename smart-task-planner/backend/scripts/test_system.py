#!/usr/bin/env python3
"""
Test script to validate Smart Task Planner setup and functionality
"""

import asyncio
import sys
import httpx
import json
from pathlib import Path
from datetime import datetime, timedelta

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))


async def test_api_endpoints():
    """Test all major API endpoints."""
    base_url = "http://localhost:8000"
    
    async with httpx.AsyncClient() as client:
        print("🧪 Testing Smart Task Planner API...")
        
        # Test health check
        print("\n1️⃣ Testing health check...")
        try:
            response = await client.get(f"{base_url}/health")
            if response.status_code == 200:
                print("✅ Health check passed")
            else:
                print(f"❌ Health check failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Health check error: {e}")
            return False
        
        # Test root endpoint
        print("\n2️⃣ Testing root endpoint...")
        try:
            response = await client.get(f"{base_url}/")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Root endpoint: {data['message']}")
            else:
                print(f"❌ Root endpoint failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Root endpoint error: {e}")
        
        # Test goal creation
        print("\n3️⃣ Testing goal creation...")
        try:
            goal_data = {
                "title": "Test Goal - Complete Python Project",
                "description": "Build a comprehensive Python application with FastAPI and AI integration",
                "target_date": (datetime.now() + timedelta(days=30)).isoformat(),
                "complexity_level": 7
            }
            
            response = await client.post(f"{base_url}/api/v1/goals/", json=goal_data)
            if response.status_code == 201:
                goal = response.json()
                goal_id = goal["id"]
                print(f"✅ Goal created: {goal['title']} (ID: {goal_id[:8]}...)")
                
                # Wait a moment for AI processing (if running)
                await asyncio.sleep(2)
                
                # Test goal retrieval
                print("\n4️⃣ Testing goal retrieval...")
                response = await client.get(f"{base_url}/api/v1/goals/{goal_id}")
                if response.status_code == 200:
                    updated_goal = response.json()
                    print(f"✅ Goal retrieved: {len(updated_goal.get('tasks', []))} tasks generated")
                else:
                    print(f"❌ Goal retrieval failed: {response.status_code}")
                
                # Test goal list
                print("\n5️⃣ Testing goal list...")
                response = await client.get(f"{base_url}/api/v1/goals/")
                if response.status_code == 200:
                    goals = response.json()
                    print(f"✅ Goal list: {len(goals)} goals found")
                else:
                    print(f"❌ Goal list failed: {response.status_code}")
                
                return goal_id
                
            else:
                print(f"❌ Goal creation failed: {response.status_code}")
                print(f"Response: {response.text}")
                
        except Exception as e:
            print(f"❌ Goal creation error: {e}")
            
        return None


async def test_ai_integration():
    """Test AI service integration (if OpenAI key is configured)."""
    print("\n🤖 Testing AI Integration...")
    
    try:
        from app.services.ai_service import ai_service
        from app.models import Goal, GoalStatus
        from datetime import datetime, timedelta
        
        # Create a test goal
        test_goal = Goal(
            title="Launch E-commerce Website",
            description="Build and deploy a full-featured e-commerce platform with payment integration",
            target_date=datetime.now() + timedelta(days=60),
            complexity_level=8,
            status=GoalStatus.DRAFT
        )
        
        print("📝 Testing goal analysis...")
        analysis = await ai_service.analyze_goal(test_goal)
        
        if analysis:
            print("✅ AI goal analysis completed")
            print(f"   📊 SMART score: {analysis.get('smart_analysis', {}).get('specific', {}).get('score', 'N/A')}/10")
            print(f"   ⏱️ Estimated duration: {analysis.get('scope_analysis', {}).get('estimated_duration_weeks', 'N/A')} weeks")
            
            print("📋 Testing task generation...")
            tasks = await ai_service.generate_tasks(test_goal, analysis)
            
            if tasks:
                print(f"✅ AI task generation completed: {len(tasks)} tasks")
                for i, task in enumerate(tasks[:3]):  # Show first 3 tasks
                    print(f"   {i+1}. {task['title']} ({task['estimated_hours']}h)")
                
                print("🔗 Testing dependency generation...")
                dependencies = await ai_service.generate_dependencies(tasks)
                
                if dependencies:
                    print(f"✅ AI dependency generation completed: {len(dependencies)} dependencies")
                else:
                    print("⚠️ No dependencies generated")
            else:
                print("❌ Task generation failed")
        else:
            print("❌ Goal analysis failed")
            
    except ImportError:
        print("⚠️ AI service not available (missing dependencies)")
    except Exception as e:
        print(f"❌ AI integration test failed: {e}")


def test_database_models():
    """Test database model definitions."""
    print("\n🗃️ Testing Database Models...")
    
    try:
        from app.models import Goal, Task, TaskDependency, GoalStatus, TaskStatus, Priority
        
        print("✅ All models imported successfully")
        
        # Test enum values
        goal_statuses = [status.value for status in GoalStatus]
        task_statuses = [status.value for status in TaskStatus] 
        priorities = [priority.value for priority in Priority]
        
        print(f"✅ Goal statuses: {', '.join(goal_statuses)}")
        print(f"✅ Task statuses: {', '.join(task_statuses)}")
        print(f"✅ Priorities: {', '.join(priorities)}")
        
    except Exception as e:
        print(f"❌ Database model test failed: {e}")


async def main():
    """Run all tests."""
    print("🎯 Smart Task Planner - System Validation")
    print("=" * 50)
    
    # Test database models
    test_database_models()
    
    # Test AI integration (if available)
    await test_ai_integration()
    
    # Test API endpoints (requires running server)
    print("\n📡 API Endpoint Tests")
    print("Note: Make sure the server is running (python scripts/dev_server.py)")
    
    try:
        goal_id = await test_api_endpoints()
        if goal_id:
            print(f"\n🎉 All tests completed! Created test goal: {goal_id[:8]}...")
        else:
            print("\n⚠️ Some tests failed - check server status")
    except Exception as e:
        print(f"\n❌ API tests failed: {e}")
        print("💡 Make sure the server is running: python scripts/dev_server.py")
    
    print("\n" + "=" * 50)
    print("✨ System validation completed!")


if __name__ == "__main__":
    asyncio.run(main())