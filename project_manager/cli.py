import argparse
from rich.console import Console
from rich.table import Table
from project_manager.manager import ProjectManager

console = Console()


def build_parser():
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI Tool"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    def command(name, help_text):
        return sub.add_parser(name, help=help_text)

    p = command("add-user", "Create a user")
    p.add_argument("--name", required=True)
    p.add_argument("--email", required=True)

    command("list-users", "List all users")

    p = command("add-project", "Create a project")
    p.add_argument("--user", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")

    command("list-projects", "List all projects")

    p = command("search-projects", "Find projects assigned to a user")
    p.add_argument("--user", required=True)

    p = command("add-contributor", "Add a project contributor")
    p.add_argument("--project", required=True)
    p.add_argument("--user", required=True)

    p = command("add-task", "Create a task")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")

    p = command("list-tasks", "List project tasks")
    p.add_argument("--project", required=True)

    p = command("complete-task", "Mark a task as complete")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)

    p = command("edit-project", "Edit a project")
    p.add_argument("--project", required=True)
    p.add_argument("--title")
    p.add_argument("--description")

    return parser


def display_table(title, columns, rows):
    table = Table(title=title)
    for column in columns:
        table.add_column(column)
    for row in rows:
        table.add_row(*[str(value) for value in row])
    console.print(table)


def run_cli(args=None):
    parser = build_parser()
    arguments = parser.parse_args(args)
    manager = ProjectManager()

    try:
        if arguments.command == "add-user":
            manager.add_user(arguments.name, arguments.email)
            console.print("[green]User created successfully![/green]")

        elif arguments.command == "list-users":
            rows = [
                (u["name"], u["email"], len(u["projects"]))
                for u in manager.list_users()
            ]
            display_table("Users", ["Name", "Email", "Projects"], rows)

        elif arguments.command == "add-project":
            manager.add_project(
                arguments.user, arguments.title, arguments.description
            )
            console.print("[green]Project created successfully![/green]")

        elif arguments.command == "list-projects":
            rows = [
                (p["title"], p["owner"], len(p["tasks"]))
                for p in manager.list_projects()
            ]
            display_table(
                "Projects", ["Title", "Owner", "Tasks"], rows
            )

        elif arguments.command == "search-projects":
            projects = manager.search_projects_by_user(arguments.user)
            rows = [(p["title"], p["owner"]) for p in projects]
            display_table(
                "User Projects", ["Title", "Owner"], rows
            )

        elif arguments.command == "add-contributor":
            manager.add_contributor(
                arguments.project, arguments.user
            )
            console.print("[green]Contributor added![/green]")

        elif arguments.command == "add-task":
            manager.add_task(
                arguments.project, arguments.title,
                arguments.description
            )
            console.print("[green]Task created successfully![/green]")

        elif arguments.command == "list-tasks":
            tasks = manager.list_tasks(arguments.project)
            rows = [
                (
                    t["title"],
                    t["description"],
                    "Complete" if t["completed"] else "Pending"
                )
                for t in tasks
            ]
            display_table(
                "Project Tasks",
                ["Title", "Description", "Status"],
                rows
            )

        elif arguments.command == "complete-task":
            manager.complete_task(arguments.project, arguments.title)
            console.print("[green]Task marked as complete![/green]")

        elif arguments.command == "edit-project":
            manager.edit_project(
                arguments.project,
                arguments.title,
                arguments.description
            )
            console.print("[green]Project updated![/green]")

    except (ValueError, OSError) as error:
        console.print(f"[red]Error: {error}[/red]")
        raise SystemExit(1)
