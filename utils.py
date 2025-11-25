import json
import os

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

def save_data(filename, data):
    """Saves data to a JSON file in the data directory."""
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

def load_data(filename):
    """Loads data from a JSON file in the data directory."""
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        return {}
    with open(filepath, "r") as f:
        return json.load(f)

def append_log(filename, entry):
    """Appends a log entry to a JSON list file."""
    data = load_data(filename)
    if not isinstance(data, list):
        data = []
    data.append(entry)
    save_data(filename, data)
