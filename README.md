# Project Management CLI

A command-line tool for managing users, their projects, and project tasks. Data is
stored locally as JSON in `data/db.json`.

## Setup

Use Python 3 and run these commands from the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

If `venv` or `pip` is unavailable on Ubuntu/Debian, install the system packages
first:

```bash
sudo apt update
sudo apt install python3-venv python3-pip
```

## Running the CLI

Run commands from the repository root with the virtual environment activated:

```bash
python main.py --help
```

### Add a user

```bash
python main.py add-user --name "Alex" --email "alex@example.com"
```

Email is optional. User names must not be empty, and a provided email must
contain `@`.

### List users

```bash
python main.py list-users
```

### Add a project

The user must already exist. Description and due date are optional.

```bash
python main.py add-project --user "Alex" --title "CLI Tool" \
  --description "A project tracking application" --due-date "2026-12-31"
```

### List projects

```bash
python main.py list-projects
```

### Add a task

The project must already exist. The assignee is optional.

```bash
python main.py add-task --project "CLI Tool" --title "Write documentation" \
  --assigned-to "Alex"
```

### Complete a task

```bash
python main.py complete-task --project "CLI Tool" --title "Write documentation"
```

Commands that add or update records save the changes to `data/db.json`.
The repository includes sample data in that file; back it up before using it
if you want to preserve the example records.

## Features

- Add users and list users with their project counts.
- Create projects for users, with optional descriptions and due dates.
- Add tasks to projects, optionally assigning a person.
- Mark tasks as completed and list projects with their task counts.
- Persist and restore nested user, project, and task data as JSON.
- Validate non-empty user names and project titles, basic email format, and
  task status values.

## Known issues and limitations

- Project and task searches use titles rather than IDs. Project titles are
  searched across all users, so duplicate titles can make a project ambiguous.
- Due dates are displayed as entered; the requested `YYYY-MM-DD` format is not
  validated.
- Email validation only checks that a provided value contains `@`.
- Task titles and assignee names are not validated.
- If the JSON database is malformed or contains invalid records, loading prints
  a warning and returns an empty list. Saving afterward can overwrite that
  database.
- Data is stored relative to the current working directory. Run the CLI from
  the repository root to use the included `data/db.json`.

## Tests

Run the unit tests from the repository root:

```bash
python -m unittest discover -s tests
```