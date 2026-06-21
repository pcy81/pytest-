import sqlite3
from pathlib import Path

from common.config_loader import ROOT_DIR, load_config


class DBClient:
    def __init__(self):
        db_path = load_config()["database"]["path"]
        self.db_path = ROOT_DIR / db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_demo_schema()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _init_demo_schema(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY,
                    username TEXT NOT NULL,
                    email TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                INSERT OR REPLACE INTO users (id, username, email)
                VALUES (1, 'Bret', 'Sincere@april.biz')
                """
            )

    def query_one(self, sql: str, params: tuple = ()):
        with self._connect() as conn:
            cursor = conn.execute(sql, params)
            row = cursor.fetchone()
            return row[0] if row else None
