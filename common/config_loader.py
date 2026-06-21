from functools import lru_cache
from pathlib import Path

import yaml


ROOT_DIR = Path(__file__).resolve().parents[1]


@lru_cache
def load_config() -> dict:
    config_path = ROOT_DIR / "config" / "config.yaml"
    with config_path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def get_base_url() -> str:
    return load_config()["base_url"].rstrip("/")


def get_timeout() -> int:
    return int(load_config().get("timeout", 10))
