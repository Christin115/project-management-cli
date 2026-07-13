import argparse
from utils.display import (
    display_users,
    display_projects,
    display_tasks
)
from services.project_manager import ProjectManager


def main():
    manager = ProjectManager()

    parser = argparse.ArgumentParser(
        description="Project Management CLI"
    )

    subparsers = parser.add_subparsers(dest="command")

    # ---------------- USERS ----------------

    add_user = subparsers.add_parser(
        "add-user",
        help="Add a new user"
    )
    add_user.add_argument("--name", required=True)

    list_users = subparsers.add_parser(
        "list-users",
        help="List all users"
    )

    # ---------------- PROJECTS ----------------

    add_project = subparsers.add_parser(
        "add-project",
        help="Add a project"
    )
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)

    list_projects = subparsers.add_parser(
        "list-projects",
        help="List projects for a user"
    )
    list_projects.add_argument("--user", required=True)

    # ---------------- TASKS ----------------

    add_task = subparsers.add_parser(
        "add-task",
        help="Add a task"
    )
    add_task.add_argument("--user", required=True)
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)

    list_tasks = subparsers.add_parser(
        "list-tasks",
        help="List tasks"
    )
    list_tasks.add_argument("--user", required=True)
    list_tasks.add_argument("--project", required=True)

    complete_task = subparsers.add_parser(
        "complete-task",
        help="Complete a task"
    )
    complete_task.add_argument("--user", required=True)
    complete_task.add_argument("--project", required=True)
    complete_task.add_argument("--title", required=True)

    args = parser.parse_args()

    if args.command == "add-user":

        if manager.add_user(args.name):
            print(f"✅ User '{args.name}' added.")
        else:
            print("❌ User already exists.")

    elif args.command == "list-users":

        users = manager.list_users()

        if not users:
            print("No users found.")
        else:
            display_users(users)

    elif args.command == "add-project":

        if manager.add_project(args.user, args.title):
            print("✅ Project added.")
        else:
            print("❌ User not found or project already exists.")

    elif args.command == "list-projects":

        projects = manager.list_projects(args.user)

        if not projects:
            print("No projects found.")     
        else:
            display_projects(projects)

    elif args.command == "add-task":

        if manager.add_task(
            args.user,
            args.project,
            args.title
        ):
            print("✅ Task added.")
        else:
            print("❌ Unable to add task.")

    elif args.command == "list-tasks":

        tasks = manager.list_tasks(
            args.user,
            args.project
        )

        if not tasks:
            print("No tasks found.")
        else:
            display_tasks(tasks)

    elif args.command == "complete-task":

        if manager.complete_task(
            args.user,
            args.project,
            args.title
        ):
            print("✅ Task completed.")
        else:
            print("❌ Task not found.")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()