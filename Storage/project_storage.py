
import json
import os

from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4


DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATA_FILE = DATA_DIR / "projects.json"


def _now():
    return datetime.now(timezone.utc).isoformat()


def _ensure_storage():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not DATA_FILE.exists():
        DATA_FILE.write_text(
            json.dumps([], ensure_ascii=False, indent=2),
            encoding="utf-8",
        )


def load_projects():
    """Load all projects from the JSON file."""

    _ensure_storage()

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            projects = json.load(file)

        if not isinstance(projects, list):
            raise ValueError("Invalid project data format.")

        return projects

    except (json.JSONDecodeError, ValueError):
        return []


def save_projects(projects):
    """Save projects atomically to the JSON file."""

    if not isinstance(projects, list):
        raise ValueError("Projects must be a list.")

    _ensure_storage()

    temporary_file = DATA_FILE.with_suffix(".tmp")

    try:
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(
                projects,
                file,
                ensure_ascii=False,
                indent=2,
            )
            file.flush()
            os.fsync(file.fileno())

        os.replace(temporary_file, DATA_FILE)

    finally:
        if temporary_file.exists():
            temporary_file.unlink()


def create_project(name, project_type, description=""):
    """Create and save a new project."""

    if not name or not name.strip():
        raise ValueError("Project name cannot be empty.")

    projects = load_projects()

    project = {
        "id": str(uuid4()),
        "name": name.strip(),
        "project_type": project_type,
        "description": description.strip(),
        "created_at": _now(),
        "updated_at": _now(),
        "messages": [],
    }

    projects.append(project)
    save_projects(projects)

    return project


def get_project(project_id):
    """Return one project by ID."""

    for project in load_projects():
        if project.get("id") == project_id:
            return project

    return None


def update_project(project_id, updates):
    """Update project information."""

    allowed_fields = {
        "name",
        "project_type",
        "description",
        "messages",
    }

    projects = load_projects()

    for project in projects:
        if project.get("id") == project_id:

            for key, value in updates.items():
                if key in allowed_fields:
                    project[key] = value

            project["updated_at"] = _now()

            save_projects(projects)
            return project

    return None


def delete_project(project_id):
    """Delete a project by ID."""

    projects = load_projects()

    updated_projects = [
        project
        for project in projects
        if project.get("id") != project_id
    ]

    if len(updated_projects) == len(projects):
        return False

    save_projects(updated_projects)
    return True


def add_message(project_id, role, content):
    """Append a conversation message to a project."""

    if role not in {"user", "assistant"}:
        raise ValueError("Invalid message role.")

    if not content or not content.strip():
        raise ValueError("Message content cannot be empty.")

    project = get_project(project_id)

    if project is None:
        return None

    messages = project.get("messages", [])

    messages.append({
        "role": role,
        "content": content.strip(),
        "timestamp": _now(),
    })

    return update_project(
        project_id,
        {"messages": messages},
    )
