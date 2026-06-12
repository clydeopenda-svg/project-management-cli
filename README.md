# Project Management CLI Tool

A Python-based Command-Line Interface (CLI) application for managing users, projects, and tasks.

## Setup Instructions

1. Clone the repository:
git clone <your-repo-url>
cd project-management-cli

2. Install dependencies:
pip install -r requirements.txt

3. Run the CLI:
python main.py --help

## CLI Commands

### Add a user
python main.py add-user --name "Alex" --email "alex@gmail.com"

### List all users
python main.py list-users

### Add a project
python main.py add-project --user "Alex" --title "CLI Tool" --description "A CLI tool" --due-date "2024-12-31"

### List projects for a user
python main.py list-projects --user "Alex"

### Add a task
python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned-to "Alex"

### List tasks for a project
python main.py list-tasks --project "CLI Tool"

### Complete a task
python main.py complete-task --project "CLI Tool" --task "Implement add-task"

## Features
- Add and list users
- Add and list projects per user
- Add and list tasks per project
- Mark tasks as complete
- Data persisted in JSON file
- Rich table output

## Known Issues
- User names are case insensitive for search
- Duplicate users can be created with different emails