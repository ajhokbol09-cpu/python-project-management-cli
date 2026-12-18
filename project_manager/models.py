from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class User:
    name: str
    email: str
    projects: list = field(default_factory=list)

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "projects": self.projects
        }


@dataclass
class Task:
    title: str
    description: str = ""
    completed: bool = False
    created_at: str = field(
        default_factory=lambda: datetime.now().isoformat()
    )

    def mark_complete(self):
        self.completed = True

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at
        }


@dataclass
class Project:
    title: str
    owner: str
    description: str = ""
    contributors: list = field(default_factory=list)
    tasks: list = field(default_factory=list)

    def add_task(self, task):
        self.tasks.append(task)

    def add_contributor(self, email):
        if email not in self.contributors:
            self.contributors.append(email)

    def to_dict(self):
        return {
            "title": self.title,
            "owner": self.owner,
            "description": self.description,
            "contributors": self.contributors,
            "tasks": [task.to_dict() for task in self.tasks]
        }
