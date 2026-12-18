import json
from project_manager.storage import Storage


def test_save_and_load(tmp_path):
    path = tmp_path / "database.json"
    storage = Storage(path)
    data = {"users": [], "projects": []}

    storage.save(data)

    assert storage.load() == data


def test_missing_file(tmp_path):
    storage = Storage(tmp_path / "missing.json")
    assert storage.load() == {"users": [], "projects": []}


def test_invalid_json(tmp_path):
    path = tmp_path / "database.json"
    path.write_text("{invalid json", encoding="utf-8")
    storage = Storage(path)

    try:
        storage.load()
        assert False, "Expected ValueError"
    except ValueError:
        assert True
