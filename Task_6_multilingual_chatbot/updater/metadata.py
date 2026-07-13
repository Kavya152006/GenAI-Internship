import os
import json

METADATA_FILE = "database/metadata.json"


def load_metadata():
    """Load processed file list."""
    if not os.path.exists(METADATA_FILE):
        return {"processed_files": []}

    with open(METADATA_FILE, "r") as f:
        return json.load(f)


def save_metadata(data):
    """Save processed file list."""
    with open(METADATA_FILE, "w") as f:
        json.dump(data, f, indent=4)