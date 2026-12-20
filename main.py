import argparse
from tabulate import tabulate
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data


def find_user(users, name):
    return next((u for u in users if u.name.lower() == name.lower()), None)


def find_project(users, title):
    for user in users:
        for project in user.projects:
            if project.title.lower() == title.lower():
                return project
    return None


def main():
    parser = argparse.ArgumentParser(description="Simple Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # 1. add-user
    p_add_user = subparsers.add_parser("add-user", help="Add a new user")
    p_add_user.add_argument("--name", required=True, help="User's name")
    p_add_user.add_argument("--email", default="", help="User's email")

    # 2. list-users
    subparsers.add_parser("list-users", help="List all users")

    # 3. add-project
    p_add_proj = subparsers.add_parser("add-project", help="Add a project to a user")
    p_add_proj.add_argument("--user", required=True, help="Owner's name")
    p_add_proj.add_argument("--title", required=True, help="Project title")
    p_add_proj.add_argument("--description", default="", help="Project description")
    p_add_proj.add_argument("--due-date", default="", help="Due date (YYYY-MM-DD)")

    # 4. list-projects
    subparsers.add_parser("list-projects", help="List all projects")

    # 5. add-task
    p_add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    p_add_task.add_argument("--project", required=True, help="Project title")
    p_add_task.add_argument("--title", required=True, help="Task title")
    p_add_task.add_argument("--assigned-to", default="", help="Assignee name")

    # 6. complete-task
    p_comp_task = subparsers.add_parser("complete-task", help="Mark a task as completed")
    p_comp_task.add_argument("--project", required=True, help="Project title")
    p_comp_task.add_argument("--title", required=True, help="Task title")

    args = parser.parse_args()
    users = load_data()

    # Route commands
    if args.command == "add-user":
        if find_user(users, args.name):
            print(f"Error: User '{args.name}' already exists.")
            return
        try:
            user = User(name=args.name, email=args.email)
            users.append(user)
            save_data(users)
            print(f"Added: {user}")
        except ValueError as e:
            print(f"Validation Error: {e}")

    elif args.command == "list-users":
        if not users:
            print("No users found.")
            return
        rows = [[u.id, u.name, u.email, len(u.projects)] for u in users]
        print(tabulate(rows, headers=["ID", "Name", "Email", "Projects"], tablefmt="grid"))

    elif args.command == "add-project":
        user = find_user(users, args.user)
        if not user:
            print(f"Error: User '{args.user}' not found.")
            return
        project = Project(title=args.title, description=args.description, due_date=args.due_date)
        user.add_project(project)
        save_data(users)
        print(f"Added '{project.title}' to user '{user.name}'.")

    elif args.command == "list-projects":
        rows = []
        for u in users:
            for p in u.projects:
                rows.append([p.id, p.title, u.name, p.due_date, len(p.tasks)])
        if not rows:
            print("No projects found.")
            return
        print(tabulate(rows, headers=["ID", "Project", "Owner", "Due Date", "Tasks"], tablefmt="grid"))

    elif args.command == "add-task":
        project = find_project(users, args.project)
        if not project:
            print(f"Error: Project '{args.project}' not found.")
            return
        task = Task(title=args.title, assigned_to=args.assigned_to)
        project.add_task(task)
        save_data(users)
        print(f"Added task '{task.title}' to project '{project.title}'.")

    elif args.command == "complete-task":
        project = find_project(users, args.project)
        if not project:
            print(f"Error: Project '{args.project}' not found.")
            return
        task = next((t for t in project.tasks if t.title.lower() == args.title.lower()), None)
        if not task:
            print(f"Error: Task '{args.title}' not found in '{project.title}'.")
            return
        task.mark_complete()
        save_data(users)
        print(f"Task '{task.title}' marked as Completed!")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()