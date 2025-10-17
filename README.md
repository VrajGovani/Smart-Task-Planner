# Smart Task Planner 📋

A modern, AI-powered task management application with automatic progress tracking.

## 🌟 Features

- **Automatic Progress Calculation**: Progress bars update automatically when you complete tasks
- **Goal Management**: Create, edit, and track goals with priorities and due dates
- **Task Management**: Link tasks to goals and mark them complete with checkboxes
- **Real-time Updates**: Dashboard reflects changes instantly
- **AI Recommendations**: Get smart suggestions for your goals and tasks
- **Beautiful UI**: Modern Material-UI design with responsive layout
- **RESTful API**: FastAPI backend with automatic Swagger documentation

## 🛠️ Technology Stack

### Frontend
- **React 18.2.0** - Component-based UI
- **TypeScript 5.0.2** - Type-safe JavaScript
- **Material-UI 5.14.15** - Modern component library
- **Vite 4.4.5** - Fast build tool and dev server

### Backend
- **FastAPI 0.104.1** - High-performance Python web framework
- **Python 3.13** - Backend programming language
- **Uvicorn 0.24.0** - ASGI server
- **SQLite3** - Lightweight database

## 📦 Installation

### Prerequisites
- Python 3.13 or higher
- Node.js 16 or higher
- npm or yarn

### Backend Setup

```bash
# Navigate to backend directory
cd smart-task-planner/backend

# Create virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install fastapi==0.104.1 uvicorn==0.24.0

# Run the server
python app_realtime_ai.py
```

The backend will start on **http://127.0.0.1:8002**

### Frontend Setup

```bash
# Navigate to frontend directory
cd smart-task-planner/smart-planner-frontend

# Install dependencies
npm install

# Run the development server
npm run dev
```

The frontend will start on **http://localhost:3000**

## 🚀 Usage

1. **Start the Backend**: Run `python app_realtime_ai.py` in the backend folder
2. **Start the Frontend**: Run `npm run dev` in the frontend folder
3. **Open Browser**: Navigate to `http://localhost:3000`
4. **Create Goals**: Go to "Goals" tab and create your first goal
5. **Add Tasks**: Go to "Tasks" tab, select a goal, and add tasks
6. **Complete Tasks**: Check the checkbox to mark tasks complete
7. **Watch Progress**: See the progress bar update automatically on the dashboard!

## 📊 API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://127.0.0.1:8002/docs
- **ReDoc**: http://127.0.0.1:8002/redoc

## 🔑 Key Features Explained

### Automatic Progress Tracking
When you mark a task as complete:
1. Frontend sends status update to backend
2. Backend updates task in database
3. Backend automatically calculates progress (completed tasks ÷ total tasks × 100)
4. Backend updates goal's progress field
5. Dashboard refreshes and shows new progress percentage

### Goal-Task Relationship
- Each task must be linked to a goal (via goal dropdown)
- Deleting a goal automatically deletes its tasks (CASCADE DELETE)
- Progress calculation requires this relationship

## 📁 Project Structure

```
unthinkable/
├── smart-task-planner/
│   ├── backend/
│   │   ├── app_realtime_ai.py      # Main FastAPI application
│   │   └── smart_planner.db         # SQLite database
│   └── smart-planner-frontend/
│       ├── src/
│       │   ├── App-enhanced.tsx     # Main React component
│       │   └── hooks/
│       │       └── useApiReal.ts    # API integration hooks
│       ├── package.json
│       └── vite.config.ts
├── DOCUMENTATION_PART1.html         # Project overview
├── DOCUMENTATION_PART2_THEORY.html  # Technology stack & backend
├── DOCUMENTATION_PART3_THEORY.html  # Frontend & database design
├── DOCUMENTATION_PART4.html         # User guide & testing
└── README.md
```

## 🎯 Assignment Details

**Student Name**: Vraj Govani  
**Registration Number**: 22BCT0016  
**Company**: Unthinkable  
**Date**: October 2025

## 🐛 Troubleshooting

### Backend won't start
- Check if port 8002 is available
- Verify Python version: `python --version`
- Reinstall dependencies: `pip install -r requirements.txt`

### Frontend won't start
- Check if port 3000 is available
- Delete `node_modules` and run `npm install` again
- Clear npm cache: `npm cache clean --force`

### CORS errors
- Ensure backend is running on port 8002
- Check CORS configuration in `app_realtime_ai.py`

### Progress not updating
- Verify task has a goal_id (selected from dropdown)
- Check browser console for errors
- Verify backend logs for progress calculation

## 📝 License

This project was created as part of an assignment for Unthinkable company.

## 👤 Author

**Vraj Govani** (22BCT0016)

---

Made with ❤️ using React, FastAPI, and Material-UI
