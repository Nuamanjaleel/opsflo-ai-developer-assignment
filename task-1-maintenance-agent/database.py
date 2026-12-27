"""SQLite storage for classified complaints.

YOUR TASK (Nuaman):
- DB_PATH = "database/maintenance.db"
- `init_db()`: CREATE TABLE IF NOT EXISTS maintenance_complaints
      (id INTEGER PRIMARY KEY AUTOINCREMENT, complaint TEXT NOT NULL,
       category TEXT NOT NULL, priority TEXT NOT NULL, reason TEXT,
       created_at TEXT DEFAULT CURRENT_TIMESTAMP)
- `save_result(result: ComplaintResult) -> int`: INSERT using ? placeholders
      (never f-strings -> SQL injection), commit, return cursor.lastrowid
- `fetch_all() -> list`: SELECT * ORDER BY id DESC
Use `with sqlite3.connect(DB_PATH) as conn:` so connections close properly.
"""
