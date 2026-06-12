import json
import os
from models.user import User
from models.project import Project
from models.task import Task

# Data file path
DATA_FILE = "data/data.json"

def save_data(users):
    """Save all users, projects and tasks to JSON file"""
    try:
        os.makedirs("data", exist_ok=True)
        data = {"users": [user.to_dict() for user in users]}
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)
        print("Data saved successfully!")
    except Exception as e:
        print(f"Error saving data: {e}")

def load_data():
    """Load all users, projects and tasks from JSON file"""
    try:
        if not os.path.exists(DATA_FILE):
            return []
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
        
        users = []
        for user_data in data.get("users", []):
            user = User(user_data["name"], user_data["email"])
            for project_data in user_data.get("projects", []):
                project = Project(
                    project_data["title"],
                    project_data["description"],
                    project_data["due_date"]
                )
                for task_data in project_data.get("tasks", []):
                    task = Task(task_data["title"], task_data["assigned_to"])
                    task._status = task_data["status"]
                    project.add_task(task)
                user.add_project(project)
            users.append(user)
        return users
    except Exception as e:
        print(f"Error loading data: {e}")
        return []