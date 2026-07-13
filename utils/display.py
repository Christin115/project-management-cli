from rich.console import Console
from rich.table import Table

console = Console()


def display_users(users):
    table = Table(title="Users")

    table.add_column("Name", style="cyan")
    table.add_column("Projects", justify="center")

    for user in users:
        table.add_row(
            user.name,
            str(len(user.projects))
        )

    console.print(table)


def display_projects(projects):
    table = Table(title="Projects")

    table.add_column("Title", style="green")
    table.add_column("Tasks", justify="center")

    for project in projects:
        table.add_row(
            project.title,
            str(len(project.tasks))
        )

    console.print(table)


def display_tasks(tasks):
    table = Table(title="Tasks")

    table.add_column("Task")
    table.add_column("Status")

    for task in tasks:

        status = (
            "[green]Completed[/green]"
            if task.completed
            else "[yellow]Pending[/yellow]"
        )

        table.add_row(
            task.title,
            status
        )

    console.print(table)