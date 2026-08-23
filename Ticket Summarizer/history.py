"""
Local persistence for triaged tickets, using SQLite (stdlib, no extra
dependency). Every ticket triaged through the app is saved here, which
powers both the History view and the Analytics Dashboard.
"""

import sqlite3
import json
from datetime import datetime, timezone
from contextlib import contextmanager

DB_PATH = "tickets.db"


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                ticket_text TEXT NOT NULL,
                summary TEXT NOT NULL,
                category TEXT NOT NULL,
                urgency TEXT NOT NULL,
                customer_name TEXT,
                customer_email TEXT,
                key_details TEXT NOT NULL,
                grounded INTEGER NOT NULL,
                kb_sources TEXT NOT NULL,
                suggested_reply TEXT NOT NULL
            )
        """)


def save_ticket(ticket_text: str, result: dict) -> str:
    """
    Saves a triaged ticket and returns its generated ticket_id (e.g.
    'TCK-1042'). The ID is derived from the DB row id so it's stable and
    consistent with what shows up in the History view later - unlike a
    client-side random number, which wouldn't match anything real.
    """
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO tickets
                (created_at, ticket_text, summary, category, urgency,
                 customer_name, customer_email, key_details, grounded,
                 kb_sources, suggested_reply)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                datetime.now(timezone.utc).isoformat(),
                ticket_text,
                result["summary"],
                result["category"],
                result["urgency"],
                result.get("customer_name"),
                result.get("customer_email"),
                json.dumps(result.get("key_details") or []),
                1 if result.get("grounded") else 0,
                json.dumps(result.get("kb_sources") or []),
                result.get("suggested_reply", ""),
            ),
        )
        row_id = cursor.lastrowid
    return f"TCK-{1000 + row_id}"


def _row_to_dict(row: sqlite3.Row) -> dict:
    return {
        "id": row["id"],
        "ticket_id": f"TCK-{1000 + row['id']}",
        "created_at": row["created_at"],
        "summary": row["summary"],
        "category": row["category"],
        "urgency": row["urgency"],
        "customer_name": row["customer_name"],
        "customer_email": row["customer_email"],
        "key_details": json.loads(row["key_details"]),
        "grounded": bool(row["grounded"]),
        "kb_sources": json.loads(row["kb_sources"]),
        "suggested_reply": row["suggested_reply"],
    }


def get_history(limit: int = 50) -> list:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM tickets ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    return [_row_to_dict(r) for r in rows]


def get_stats() -> dict:
    """
    Aggregate counts for the dashboard: totals, grounded vs escalated,
    and breakdowns by category and urgency.
    """
    with get_connection() as conn:
        total = conn.execute("SELECT COUNT(*) AS c FROM tickets").fetchone()["c"]
        grounded = conn.execute("SELECT COUNT(*) AS c FROM tickets WHERE grounded = 1").fetchone()["c"]

        category_rows = conn.execute(
            "SELECT category, COUNT(*) AS c FROM tickets GROUP BY category ORDER BY c DESC"
        ).fetchall()
        urgency_rows = conn.execute(
            "SELECT urgency, COUNT(*) AS c FROM tickets GROUP BY urgency"
        ).fetchall()

    return {
        "total": total,
        "grounded": grounded,
        "escalated": total - grounded,
        "by_category": {r["category"]: r["c"] for r in category_rows},
        "by_urgency": {r["urgency"]: r["c"] for r in urgency_rows},
    }
