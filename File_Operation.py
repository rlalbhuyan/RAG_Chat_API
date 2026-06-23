import json
import os


def read_json_array(file_path):
    """
    Read a JSON array from a file.
    Returns an empty list if the file does not exist,
    is empty, or contains invalid JSON.
    """
    if not os.path.exists(file_path):
        return []

    if os.path.getsize(file_path) == 0:
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Ensure the root object is a list
        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        return []


def write_json_array(file_path, data):
    """
    Write a JSON array to a file.
    """
    if not isinstance(data, list):
        raise ValueError("Data must be a list.")

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)