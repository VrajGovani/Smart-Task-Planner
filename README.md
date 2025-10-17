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


