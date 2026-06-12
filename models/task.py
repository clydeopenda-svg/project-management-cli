class Task:
    """Task class — represents a task in a project"""
    
    # Class attribute — ID counter
    _id_counter = 1
    
    # Valid statuses
    VALID_STATUSES = ["pending", "in_progress", "complete"]
    
    def __init__(self, title, assigned_to="Unassigned"):
        self.id = Task._id_counter
        Task._id_counter += 1
        self._title = title
        self._status = "pending"
        self._assigned_to = assigned_to
    
    # Property for title
    @property
    def title(self):
        return self._title
    
    @title.setter
    def title(self, value):
        if len(value) == 0:
            raise ValueError("Title cannot be empty")
        self._title = value
    
    # Property for status
    @property
    def status(self):
        return self._status
    
    @status.setter
    def status(self, value):
        if value not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of {self.VALID_STATUSES}")
        self._status = value
    
    # Property for assigned_to
    @property
    def assigned_to(self):
        return self._assigned_to
    
    @assigned_to.setter
    def assigned_to(self, value):
        self._assigned_to = value
    
    def complete(self):
        """Mark task as complete"""
        self._status = "complete"
        print(f"Task '{self._title}' marked as complete!")
    
    def to_dict(self):
        """Convert task to dictionary for JSON storage"""
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to
        }
    
    def __str__(self):
        return f"Task: {self.title} | Status: {self.status} | Assigned to: {self.assigned_to}"
    
    def __repr__(self):
        return f"Task(id={self.id}, title={self.title}, status={self.status})"