"""SQLite storage for classified complaints."""
import sqlite3
from pathlib import Path

from models import ComplaintResult

DB_PATH = Path(__file__).parent / "database" / "maintenance.db"


def init_db() -> None:
    """Create the database file and table if they do not exist yet."""
    DB_PATH.parent.mkdir(exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS maintenance_complaints (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   complaint TEXT NOT NULL,
                   category TEXT NOT NULL,
                   priority TEXT NOT NULL,
                   reason TEXT,
                   created_at TEXT DEFAULT CURRENT_TIMESTAMP
               )"""
        )


def save_result(result: ComplaintResult) -> int:
    """Insert one result and return its new row id.
    The ? placeholders let sqlite3 escape values safely (prevents SQL injection)."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            "INSERT INTO maintenance_complaints (complaint, category, priority, reason) VALUES (?, ?, ?, ?)",
            (result.complaint, result.category, result.priority, result.reason),
        )
        return cursor.lastrowid


def fetch_all() -> list[dict]:
    """Return all stored complaints, newest first."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM maintenance_complaints ORDER BY id DESC").fetchall()
        return [dict(r) for r in rows]
