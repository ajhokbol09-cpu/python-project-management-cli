import pytest
from project_manager.manager import ProjectManager
from project_manager.storage import Storage


@pytest.fixture
def manager(tmp_path):
    return ProjectManager(Storage(tmp_path / "database.json"))


def test_add_user(manager):
    manager.add_user("Alex", "alex@example.com")
    assert len(manager.list_users()) == 1


def test_duplicate_user(manager):
    manager.add_user("Alex", "alex@example.com")
    with pytest.raises(ValueError):
        manager.add_user("Alex", "alex@example.com")


def test_project_and_task(manager):
    manager.add_user("Alex", "alex@example.com")
    manager.add_project("Alex", "CLI Tool")
    manager.add_task("CLI Tool", "Build CLI")
    assert len(manager.list_tasks("CLI Tool")) == 1


def test_complete_task(manager):
    manager.add_user("Alex", "alex@example.com")
    manager.add_project("Alex", "CLI Tool")
    manager.add_task("CLI Tool", "Build CLI")
    manager.complete_task("CLI Tool", "Build CLI")
    assert manager.list_tasks("CLI Tool")[0]["completed"] is True


def test_contributors(manager):
    manager.add_user("Alex", "alex@example.com")
    manager.add_user("Sam", "sam@example.com")
    manager.add_project("Alex", "CLI Tool")
    manager.add_contributor("CLI Tool", "Sam")
    assert "sam@example.com" in manager.find_project("CLI Tool")["contributors"]


def test_edit_project(manager):
    manager.add_user("Alex", "alex@example.com")
    manager.add_project("Alex", "CLI Tool")
    manager.edit_project("CLI Tool", new_title="Team CLI")
    assert manager.find_project("Team CLI")["title"] == "Team CLI"
