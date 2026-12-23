import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("applytrack.db")


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL,
                owner TEXT,
                due_date TEXT,
                done INTEGER NOT NULL DEFAULT 0,
                source_note TEXT
            )
            """
        )


def add_items(items, source_note):
    with get_connection() as connection:
        connection.executemany(
            """
            INSERT INTO items (task, owner, due_date, done, source_note)
            VALUES (?, ?, ?, 0, ?)
            """,
            [
                (
                    item["task"],
                    item.get("owner"),
                    item.get("due_date"),
                    source_note,
                )
                for item in items
            ],
        )


def list_items():
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT * FROM items
            ORDER BY done ASC,
                     CASE WHEN due_date IS NULL OR due_date = '' THEN 1 ELSE 0 END,
                     due_date ASC,
                     id DESC
            """
        ).fetchall()
    return [dict(row) for row in rows]


def update_item(item_id, task, owner, due_date, done):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE items
            SET task = ?, owner = ?, due_date = ?, done = ?
            WHERE id = ?
            """,
            (task, owner or None, due_date or None, int(done), item_id),
        )


def delete_item(item_id):
    with get_connection() as connection:
        connection.execute("DELETE FROM items WHERE id = ?", (item_id,))
