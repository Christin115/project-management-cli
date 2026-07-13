import json
from pathlib import Path
from models.user import User


DATABASE = Path("data/database.json")


def load_data():
    """Load users from the JSON database."""

    if not DATABASE.exists():
        return []

    try:
        with open(DATABASE, "r") as file:
            data = json.load(file)
            return [User.from_dict(user) for user in data.get("users", [])]

    except json.JSONDecodeError:
        print("Database is corrupted. Starting with an empty database.")
        return []

    except Exception as e:
        print(f"Error loading database: {e}")
        return []


def save_data(users):
    """Save users to the JSON database."""

    data = {
        "users": [user.to_dict() for user in users]
    }

    try:
        DATABASE.parent.mkdir(exist_ok=True)

        with open(DATABASE, "w") as file:
            json.dump(data, file, indent=4)

    except Exception as e:
        print(f"Error saving database: {e}")