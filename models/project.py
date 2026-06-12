from datetime import datetime

class Project:
    """Project class — represents a project owned by a user"""
    
    # Class attribute — ID counter
    _id_counter = 1
    
    def __init__(self, title, description, due_date):
        self.id = Project._id_counter
        Project._id_counter += 1
        self._title = title
        self._description = description
        self._due_date = None
        self.tasks = []
        self.due_date = due_date  # use the setter for validation
    
    # Property for title
    @property
    def title(self):
        return self._title
    
    @title.setter
    def title(self, value):
        if len(value) == 0:
            raise ValueError("Title cannot be empty")
        self._title = value
    
    # Property for description
    @property
    def description(self):
        return self._description
    
    @description.setter
    def description(self, value):
        self._description = value
    
    # Property for due_date
    @property
    def due_date(self):
        return self._due_date
    
    @due_date.setter
    def due_date(self, value):
        try:
            datetime.strptime(value, "%Y-%m-%d")
            self._due_date = value
        except ValueError:
            raise ValueError("Invalid date format. Use YYYY-MM-DD")
    
    def add_task(self, task):
        """Add a task to this project"""
        self.tasks.append(task)
        print(f"Task '{task.title}' added to project '{self.title}'")
    
    def get_tasks(self):
        """Get all tasks for this project"""
        return self.tasks
    
    def get_pending_tasks(self):
        """Get all pending tasks"""
        return [t for t in self.tasks if t.status != "complete"]
    
    def get_completed_tasks(self):
        """Get all completed tasks"""
        return [t for t in self.tasks if t.status == "complete"]
    
    def to_dict(self):
        """Convert project to dictionary for JSON storage"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [t.to_dict() for t in self.tasks]
        }
    
    def __str__(self):
        return f"Project: {self.title} | Due: {self.due_date} | Tasks: {len(self.tasks)}"
    
    def __repr__(self):
        return f"Project(id={self.id}, title={self.title}, due_date={self.due_date})"