from project_manager.models import User, Project, Task


def test_user_creation():
    user = User("Alex", "alex@example.com")
    assert user.name == "Alex"
    assert user.projects == []


def test_task_completion():
    task = Task("Build CLI")
    task.mark_complete()
    assert task.completed is True


def test_project_relationships():
    project = Project("CLI Tool", "alex@example.com")
    project.add_task(Task("Build CLI"))
    project.add_contributor("sam@example.com")
    assert len(project.tasks) == 1
    assert "sam@example.com" in project.contributors
