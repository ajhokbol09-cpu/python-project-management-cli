import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "database.json"


class Storage:
    def __init__(self, file_path=DATA_FILE):
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

    def load(self):
        if not self.file_path.exists():
            return {"users": [], "projects": []}

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError("Database must contain a JSON object.")

            data.setdefault("users", [])
            data.setdefault("projects", [])
            return data

        except json.JSONDecodeError as error:
            raise ValueError("Database JSON is corrupted.") from error

    def save(self, data):
        temporary_file = self.file_path.with_suffix(".tmp")

        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        temporary_file.replace(self.file_path)
