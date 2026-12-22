"""JSON file storage for users, expenses and budgets."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "tracker_data.json"

def load_data():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        return {"users": {}, "expenses": {}, "budgets": {}}
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        data.setdefault("users", {})
        data.setdefault("expenses", {})
        data.setdefault("budgets", {})
        return data
    except (json.JSONDecodeError, OSError):
        return {"users": {}, "expenses": {}, "budgets": {}}

def save_data(data):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
