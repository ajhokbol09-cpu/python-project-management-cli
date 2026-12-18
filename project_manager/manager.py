from project_manager.models import User, Project, Task
from project_manager.storage import Storage


class ProjectManager:
    def __init__(self, storage=None):
        self.storage = storage or Storage()
        self.data = self.storage.load()

    def save(self):
        self.storage.save(self.data)

    def add_user(self, name, email):
        if not name.strip() or not email.strip():
            raise ValueError("Name and email are required.")

        if any(u["email"].lower() == email.lower()
               for u in self.data["users"]):
            raise ValueError("A user with this email already exists.")

        user = User(name.strip(), email.strip())
        self.data["users"].append(user.to_dict())
        self.save()
        return user

    def list_users(self):
        return self.data["users"]

    def find_user(self, identifier):
        for user in self.data["users"]:
            if (user["name"].casefold() == identifier.casefold()
                    or user["email"].casefold() == identifier.casefold()):
                return user
        raise ValueError(f"User '{identifier}' not found.")

    def add_project(self, user_identifier, title, description=""):
        if not title.strip():
            raise ValueError("Project title is required.")

        user = self.find_user(user_identifier)

        if any(p["title"].casefold() == title.casefold()
               for p in self.data["projects"]):
            raise ValueError("A project with this title already exists.")

        project = Project(title.strip(), user["email"], description.strip())
        project.add_contributor(user["email"])

        self.data["projects"].append(project.to_dict())
        user["projects"].append(project.title)
        self.save()
        return project

    def list_projects(self):
        return self.data["projects"]

    def find_project(self, title):
        for project in self.data["projects"]:
            if project["title"].casefold() == title.casefold():
                return project
        raise ValueError(f"Project '{title}' not found.")

    def search_projects_by_user(self, identifier):
        user = self.find_user(identifier)
        return [
            project for project in self.data["projects"]
            if project["owner"] == user["email"]
            or user["email"] in project["contributors"]
        ]

    def add_contributor(self, project_title, user_identifier):
        project = self.find_project(project_title)
        user = self.find_user(user_identifier)
        project["contributors"] = list(
            dict.fromkeys(project["contributors"] + [user["email"]])
        )
        self.save()

    def add_task(self, project_title, title, description=""):
        if not title.strip():
            raise ValueError("Task title is required.")

        project = self.find_project(project_title)

        if any(t["title"].casefold() == title.casefold()
               for t in project["tasks"]):
            raise ValueError("This task already exists in the project.")

        task = Task(title.strip(), description.strip())
        project["tasks"].append(task.to_dict())
        self.save()
        return task

    def list_tasks(self, project_title):
        return self.find_project(project_title)["tasks"]

    def complete_task(self, project_title, task_title):
        project = self.find_project(project_title)

        for task in project["tasks"]:
            if task["title"].casefold() == task_title.casefold():
                task["completed"] = True
                self.save()
                return task

        raise ValueError(f"Task '{task_title}' not found.")

    def edit_project(self, project_title, new_title=None,
                     description=None):
        project = self.find_project(project_title)

        if new_title is not None:
            if not new_title.strip():
                raise ValueError("New project title cannot be empty.")

            if any(
                p is not project
                and p["title"].casefold() == new_title.casefold()
                for p in self.data["projects"]
            ):
                raise ValueError("That project title is already in use.")

            old_title = project["title"]
            project["title"] = new_title.strip()

            for user in self.data["users"]:
                user["projects"] = [
                    project["title"] if title == old_title else title
                    for title in user["projects"]
                ]

        if description is not None:
            project["description"] = description.strip()

        self.save()
        return project
