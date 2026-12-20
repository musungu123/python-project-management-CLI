import json
import os
from models.user import User
from models.project import Project
from models.task import Task

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "db.json")


def save_data(users, filepath=DATA_FILE):
    """
    Serialize and save a list of User objects to a JSON file.

    Args:
        users (list[User]): List of User objects to persist.
        filepath (str): Destination JSON file path.
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    data = [user.to_dict() for user in users]
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def load_data(filepath=DATA_FILE):
    """
    Load and deserialize User objects from a JSON file.

    Returns an empty list if the file does not exist or contains invalid JSON.

    Args:
        filepath (str): Source JSON file path.

    Returns:
        list[User]: Reconstructed User objects with their projects and tasks.
    """
    if not os.path.exists(filepath):
        return []

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
            return [User.from_dict(u, Project, Task) for u in raw_data]
    except (json.JSONDecodeError, KeyError, ValueError) as e:
        print(f"Warning: Could not read data file ({e}). Starting with empty data.")
        return []