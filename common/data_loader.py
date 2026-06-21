import json
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]


def load_json_data(relative_path: str) -> list[dict]:
    file_path = ROOT_DIR / relative_path
    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError(f"Test data must be a list: {file_path}")
    return data
