from rich.console import Console
from rich.table import Table

console = Console()

def print_users_table(users):
    """Print users in a rich table"""
    if not users:
        console.print("[red]No users found.[/red]")
        return
    
    table = Table(title="Users")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Email", style="blue")
    table.add_column("Projects", style="magenta")
    
    for user in users:
        table.add_row(
            str(user.id),
            user.name,
            user.email,
            str(len(user.projects))
        )
    console.print(table)

def print_projects_table(projects):
    """Print projects in a rich table"""
    if not projects:
        console.print("[red]No projects found.[/red]")
        return
    
    table = Table(title="Projects")
    table.add_column("ID", style="cyan")
    table.add_column("Title", style="green")
    table.add_column("Description", style="blue")
    table.add_column("Due Date", style="magenta")
    table.add_column("Tasks", style="yellow")
    
    for project in projects:
        table.add_row(
            str(project.id),
            project.title,
            project.description,
            project.due_date,
            str(len(project.tasks))
        )
    console.print(table)

def print_tasks_table(tasks):
    """Print tasks in a rich table"""
    if not tasks:
        console.print("[red]No tasks found.[/red]")
        return
    
    table = Table(title="Tasks")
    table.add_column("ID", style="cyan")
    table.add_column("Title", style="green")
    table.add_column("Status", style="blue")
    table.add_column("Assigned To", style="magenta")
    
    for task in tasks:
        status_color = "green" if task.status == "complete" else "yellow"
        table.add_row(
            str(task.id),
            task.title,
            f"[{status_color}]{task.status}[/{status_color}]",
            task.assigned_to
        )
    console.print(table)