import pytest
from models.user import User, Person
from models.project import Project
from models.task import Task

# Test Person class
def test_person_name():
    person = Person("John", "john@gmail.com")
    assert person.name == "John"

def test_person_email():
    person = Person("John", "john@gmail.com")
    assert person.email == "john@gmail.com"

def test_person_invalid_email():
    with pytest.raises(ValueError):
        person = Person("John", "invalid-email")
        person.email = "invalid-email"

def test_person_empty_name():
    with pytest.raises(ValueError):
        person = Person("John", "john@gmail.com")
        person.name = ""

# Test User class
def test_user_creation():
    user = User("Alice", "alice@gmail.com")
    assert user.name == "Alice"
    assert user.email == "alice@gmail.com"
    assert user.projects == []

def test_user_add_project():
    user = User("Bob", "bob@gmail.com")
    project = Project("Test Project", "Description", "2024-12-31")
    user.add_project(project)
    assert len(user.projects) == 1

def test_user_find_by_name():
    user = User("Charlie", "charlie@gmail.com")
    found = User.find_by_name("Charlie")
    assert found is not None
    assert found.name == "Charlie"

# Test Project class
def test_project_creation():
    project = Project("My Project", "Description", "2024-12-31")
    assert project.title == "My Project"
    assert project.description == "Description"
    assert project.due_date == "2024-12-31"

def test_project_invalid_date():
    with pytest.raises(ValueError):
        project = Project("My Project", "Description", "invalid-date")

def test_project_add_task():
    project = Project("My Project", "Description", "2024-12-31")
    task = Task("My Task", "John")
    project.add_task(task)
    assert len(project.tasks) == 1

# Test Task class
def test_task_creation():
    task = Task("My Task", "John")
    assert task.title == "My Task"
    assert task.status == "pending"
    assert task.assigned_to == "John"

def test_task_complete():
    task = Task("My Task", "John")
    task.complete()
    assert task.status == "complete"

def test_task_invalid_status():
    with pytest.raises(ValueError):
        task = Task("My Task", "John")
        task.status = "invalid-status"