import argparse
from models.user import User
from models.project import Project
from models.task import Task
from utils.file_io import save_data, load_data
from utils.helpers import print_users_table, print_projects_table, print_tasks_table
from rich.console import Console

console = Console()

def main():
    # Load existing data
    users = load_data()
    
    # Reload users into User.all_users
    User.all_users = users

    # Set up argument parser
    parser = argparse.ArgumentParser(
        description="Project Management CLI Tool",
        formatter_class=argparse.RawTextHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest="command")

    # add-user command
    add_user_parser = subparsers.add_parser("add-user", help="Add a new user")
    add_user_parser.add_argument("--name", required=True, help="User's name")
    add_user_parser.add_argument("--email", required=True, help="User's email")

    # list-users command
    subparsers.add_parser("list-users", help="List all users")

    # add-project command
    add_project_parser = subparsers.add_parser("add-project", help="Add a new project")
    add_project_parser.add_argument("--user", required=True, help="User's name")
    add_project_parser.add_argument("--title", required=True, help="Project title")
    add_project_parser.add_argument("--description", required=True, help="Project description")
    add_project_parser.add_argument("--due-date", required=True, help="Due date (YYYY-MM-DD)")

    # list-projects command
    list_projects_parser = subparsers.add_parser("list-projects", help="List projects for a user")
    list_projects_parser.add_argument("--user", required=True, help="User's name")

    # add-task command
    add_task_parser = subparsers.add_parser("add-task", help="Add a task to a project")
    add_task_parser.add_argument("--project", required=True, help="Project title")
    add_task_parser.add_argument("--title", required=True, help="Task title")
    add_task_parser.add_argument("--assigned-to", default="Unassigned", help="Assigned to")

    # list-tasks command
    list_tasks_parser = subparsers.add_parser("list-tasks", help="List tasks for a project")
    list_tasks_parser.add_argument("--project", required=True, help="Project title")

    # complete-task command
    complete_task_parser = subparsers.add_parser("complete-task", help="Mark a task as complete")
    complete_task_parser.add_argument("--project", required=True, help="Project title")
    complete_task_parser.add_argument("--task", required=True, help="Task title")

    args = parser.parse_args()

    # Handle commands
    if args.command == "add-user":
        try:
            user = User(args.name, args.email)
            save_data(User.all_users)
            console.print(f"[green]User '{args.name}' added successfully![/green]")
        except ValueError as e:
            console.print(f"[red]Error: {e}[/red]")

    elif args.command == "list-users":
        print_users_table(User.all_users)

    elif args.command == "add-project":
        user = User.find_by_name(args.user)
        if not user:
            console.print(f"[red]User '{args.user}' not found![/red]")
            return
        try:
            project = Project(args.title, args.description, args.due_date)
            user.add_project(project)
            save_data(User.all_users)
            console.print(f"[green]Project '{args.title}' added successfully![/green]")
        except ValueError as e:
            console.print(f"[red]Error: {e}[/red]")

    elif args.command == "list-projects":
        user = User.find_by_name(args.user)
        if not user:
            console.print(f"[red]User '{args.user}' not found![/red]")
            return
        print_projects_table(user.get_projects())

    elif args.command == "add-task":
        # Find project across all users
        project = None
        for user in User.all_users:
            for p in user.projects:
                if p.title.lower() == args.project.lower():
                    project = p
                    break
        if not project:
            console.print(f"[red]Project '{args.project}' not found![/red]")
            return
        try:
            task = Task(args.title, args.assigned_to)
            project.add_task(task)
            save_data(User.all_users)
            console.print(f"[green]Task '{args.title}' added successfully![/green]")
        except ValueError as e:
            console.print(f"[red]Error: {e}[/red]")

    elif args.command == "list-tasks":
        project = None
        for user in User.all_users:
            for p in user.projects:
                if p.title.lower() == args.project.lower():
                    project = p
                    break
        if not project:
            console.print(f"[red]Project '{args.project}' not found![/red]")
            return
        print_tasks_table(project.get_tasks())

    elif args.command == "complete-task":
        project = None
        for user in User.all_users:
            for p in user.projects:
                if p.title.lower() == args.project.lower():
                    project = p
                    break
        if not project:
            console.print(f"[red]Project '{args.project}' not found![/red]")
            return
        task = None
        for t in project.tasks:
            if t.title.lower() == args.task.lower():
                task = t
                break
        if not task:
            console.print(f"[red]Task '{args.task}' not found![/red]")
            return
        task.complete()
        save_data(User.all_users)

    else:
        parser.print_help()

if __name__ == "__main__":
    main()