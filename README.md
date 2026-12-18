# Python Project Management CLI Tool

A Python command-line application for managing users, projects and tasks.

## Features
- Create and list users.
- Create and edit projects.
- Assign project owners and multiple contributors.
- Add, list and complete tasks.
- Search projects by user.
- Persist information using JSON.
- Rich terminal tables and argparse commands.
- Automated tests using pytest.

## Requirements
- Python 3.10+
- Packages listed in requirements.txt

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Commands

```bash
python3 main.py --help
python3 main.py add-user --name "Alex" --email "alex@example.com"
python3 main.py add-user --name "Sam" --email "sam@example.com"
python3 main.py list-users
python3 main.py add-project --user "Alex" --title "CLI Tool" --description "Project tracker"
python3 main.py list-projects
python3 main.py search-projects --user "Alex"
python3 main.py add-contributor --project "CLI Tool" --user "Sam"
python3 main.py add-task --project "CLI Tool" --title "Implement add-task"
python3 main.py list-tasks --project "CLI Tool"
python3 main.py complete-task --project "CLI Tool" --title "Implement add-task"
python3 main.py edit-project --project "CLI Tool" --title "Project Tracker"
python3 main.py list-tasks --project "Project Tracker"
```

## Testing

```bash
pytest -v
```

## Data

Application data is saved in `data/database.json`.
