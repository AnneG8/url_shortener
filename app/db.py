import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DB_PATH = Path("db.sqlite3")


def get_connection() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


def init_db() -> None:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS urls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                original_url TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )


def code_exists(code: str) -> bool:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT 1 FROM urls WHERE code = ?",
            (code,),
        )
        return cursor.fetchone() is not None


def insert_url(code: str, original_url: str) -> None:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO urls (code, original_url, created_at)
            VALUES (?, ?, ?)
            """,
            (code, original_url, datetime.now(timezone.utc).isoformat()),
        )


def get_url_by_code(code: str) -> str | None:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT original_url FROM urls WHERE code = ?",
            (code,),
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return row[0]
