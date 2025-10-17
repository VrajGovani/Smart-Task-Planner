#!/usr/bin/env python3
"""
Smart Task Planner Backend Setup Script

This script provides a complete setup for the backend development environment.
It handles dependency installation, database setup, and environment configuration.
"""

import os
import sys
import subprocess
import asyncio
from pathlib import Path

def print_banner():
    """Print setup banner."""
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                 🎯 Smart Task Planner Setup                  ║
    ║              AI-Powered Task Planning System                 ║
    ╚══════════════════════════════════════════════════════════════╝
    """)

def check_python_version():
    """Check if Python version is compatible."""
    print("🐍 Checking Python version...")
    
    if sys.version_info < (3, 11):
        print("❌ Python 3.11+ is required")
        print(f"   Current version: {sys.version}")
        return False
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def install_dependencies():
    """Install Python dependencies."""
    print("\n📦 Installing dependencies...")
    
    try:
        subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], check=True, cwd=Path(__file__).parent.parent)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def setup_environment():
    """Setup environment configuration."""
    print("\n⚙️ Setting up environment...")
    
    env_file = Path(__file__).parent.parent / ".env"
    env_example = Path(__file__).parent.parent / ".env.example"
    
    if not env_file.exists() and env_example.exists():
        try:
            env_file.write_text(env_example.read_text())
            print("✅ Environment file created from template")
            print("⚠️  Please update .env with your OpenAI API key and other settings")
            return True
        except Exception as e:
            print(f"❌ Failed to create environment file: {e}")
            return False
    elif env_file.exists():
        print("✅ Environment file already exists")
        return True
    else:
        print("❌ No environment template found")
        return False

def check_docker():
    """Check if Docker is available."""
    print("\n🐳 Checking Docker availability...")
    
    try:
        subprocess.run(["docker", "--version"], check=True, capture_output=True)
        print("✅ Docker is available")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("⚠️  Docker not found (optional for development)")
        return False

def start_database():
    """Start database using Docker Compose."""
    print("\n🗄️ Starting database services...")
    
    try:
        subprocess.run([
            "docker-compose", "up", "-d", "postgres", "redis"
        ], check=True, cwd=Path(__file__).parent.parent)
        print("✅ Database services started")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start database: {e}")
        print("💡 You can start manually with: docker-compose up -d postgres redis")
        return False

async def setup_database():
    """Setup database schema."""
    print("\n🏗️ Setting up database schema...")
    
    try:
        # Import and run database initialization
        sys.path.insert(0, str(Path(__file__).parent.parent))
        from scripts.init_db import create_database
        
        await create_database()
        print("✅ Database schema created")
        return True
    except Exception as e:
        print(f"❌ Database setup failed: {e}")
        print("💡 You can run manually with: python scripts/init_db.py")
        return False

def create_directories():
    """Create necessary directories."""
    print("\n📁 Creating directories...")
    
    directories = [
        "uploads",
        "logs",
        "exports"
    ]
    
    for dir_name in directories:
        dir_path = Path(__file__).parent.parent / dir_name
        dir_path.mkdir(exist_ok=True)
        print(f"✅ Created {dir_name}/ directory")

def print_next_steps():
    """Print next steps for the user."""
    print("""
    🎉 Setup completed successfully!
    
    📋 Next Steps:
    
    1️⃣ Configure your environment:
       • Edit .env file with your OpenAI API key
       • Update database credentials if needed
    
    2️⃣ Start the development server:
       python scripts/dev_server.py
       
    3️⃣ View API documentation:
       http://localhost:8000/docs
    
    4️⃣ Test the system:
       python scripts/test_system.py
    
    📚 Additional Resources:
    • README.md - Project documentation
    • ARCHITECTURE.md - Technical architecture
    • docker-compose.yml - Infrastructure setup
    
    🚀 Happy coding!
    """)

async def main():
    """Main setup function."""
    print_banner()
    
    # Pre-flight checks
    if not check_python_version():
        sys.exit(1)
    
    # Setup steps
    steps = [
        ("Installing dependencies", install_dependencies),
        ("Setting up environment", setup_environment),
        ("Creating directories", create_directories),
    ]
    
    # Optional steps
    docker_available = check_docker()
    if docker_available:
        steps.append(("Starting database", start_database))
        steps.append(("Setting up database", lambda: asyncio.run(setup_database())))
    
    # Execute setup steps
    for step_name, step_func in steps:
        print(f"\n🔄 {step_name}...")
        if callable(step_func):
            try:
                if asyncio.iscoroutinefunction(step_func):
                    result = await step_func()
                else:
                    result = step_func()
                
                if not result:
                    print(f"⚠️  {step_name} had issues but continuing...")
            except Exception as e:
                print(f"❌ {step_name} failed: {e}")
    
    print_next_steps()

if __name__ == "__main__":
    asyncio.run(main())