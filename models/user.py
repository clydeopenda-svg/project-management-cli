class Person:
    """Base class for all people in the system"""
    
    # Class attribute — ID counter
    _id_counter = 1
    
    def __init__(self, name, email):
        self.id = Person._id_counter
        Person._id_counter += 1
        self._name = name
        self._email = email
    
    # Property for name
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if len(value) == 0:
            raise ValueError("Name cannot be empty")
        self._name = value
    
    # Property for email
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Invalid email address")
        self._email = value
    
    def __str__(self):
        return f"{self._name} ({self._email})"
    
    def __repr__(self):
        return f"Person(id={self.id}, name={self._name}, email={self._email})"


class User(Person):
    """User class — inherits from Person"""
    
    # Class attribute — stores all users
    all_users = []
    
    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []
        User.all_users.append(self)
    
    def add_project(self, project):
        """Add a project to this user"""
        self.projects.append(project)
        print(f"Project '{project.title}' added to {self.name}")
    
    def get_projects(self):
        """Get all projects for this user"""
        return self.projects
    
    @classmethod
    def find_by_name(cls, name):
        """Find a user by name"""
        for user in cls.all_users:
            if user.name.lower() == name.lower():
                return user
        return None
    
    @classmethod
    def list_all(cls):
        """List all users"""
        return cls.all_users
    
    def to_dict(self):
        """Convert user to dictionary for JSON storage"""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [p.to_dict() for p in self.projects]
        }
    
    def __str__(self):
        return f"User: {self.name} | Email: {self.email} | Projects: {len(self.projects)}"
    
    def __repr__(self):
        return f"User(id={self.id}, name={self.name}, email={self.email})"