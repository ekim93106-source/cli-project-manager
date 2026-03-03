import json
import os

DATA_FILE = "data/data.json"


def load_data():
    """Load data from JSON file safely"""
    if not os.path.exists(DATA_FILE):
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

            
            if not isinstance(data, dict):
                return {
                    "users": [],
                    "projects": [],
                    "tasks": []
                }

            
            data.setdefault("users", [])
            data.setdefault("projects", [])
            data.setdefault("tasks", [])

            return data

    except json.JSONDecodeError:
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }


def save_data(data):
    """Save data to JSON file safely"""
    if not isinstance(data, dict):
        print("Error: Data must be a dictionary. Not saving.")
        return

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)