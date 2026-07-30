"""Lead validation, Llama processing, and SQLite persistence."""

from __future__ import annotations

import json
import os
import sqlite3
from pathlib import Path

from notifier import notify_salesperson
from router import assign_salesperson
from llm import extract_lead, summarize_lead


DATABASE_PATH = Path(
    os.environ.get(
        "LEADS_DATABASE",
        Path(__file__).with_name("leads.db"),
    )
)


def initialise_database() -> None:
    """Create the database if it doesn't exist."""

    print("Initializing database...")
    print(f"Database path: {DATABASE_PATH}")

    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS leads (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                raw_lead TEXT NOT NULL,

                extracted_lead TEXT NOT NULL,

                summary TEXT NOT NULL,

                assigned_to TEXT,

                status TEXT DEFAULT 'New',

                created_at TEXT DEFAULT CURRENT_TIMESTAMP

            )
            """
        )
        connection.commit()

    print("Database initialized.")


def process_lead(lead: dict):

    if not lead:
        raise ValueError("Lead cannot be empty.")

    extracted = extract_lead(lead)

    summary = summarize_lead(extracted)

    assigned_to = assign_salesperson(extracted)

    notify_salesperson(
        assigned_to,
        extracted,
        summary
    )

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.execute(
            """
            INSERT INTO leads
            (
                raw_lead,
                extracted_lead,
                summary,
                assigned_to
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                json.dumps(lead, ensure_ascii=False),
                json.dumps(extracted, ensure_ascii=False),
                summary,
                assigned_to
            ),
        )

        connection.commit()

        lead_id = cursor.lastrowid

    return {
        "id": lead_id,
        "assigned_to": assigned_to,
        "extracted": extracted,
        "summary": summary,
        "status": "New",
    }

def get_all_leads():

    with sqlite3.connect(DATABASE_PATH) as connection:

        connection.row_factory = sqlite3.Row

        rows = connection.execute(
            """
            SELECT *
            FROM leads
            ORDER BY id DESC
            """
        ).fetchall()

    return [dict(row) for row in rows]


def get_lead(lead_id):

    with sqlite3.connect(DATABASE_PATH) as connection:

        connection.row_factory = sqlite3.Row

        row = connection.execute(
            """
            SELECT *
            FROM leads
            WHERE id = ?
            """,
            (lead_id,)
        ).fetchone()

    if row is None:
        return None

    return dict(row)


def update_status(lead_id, status):

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.execute(
            """
            UPDATE leads
            SET status = ?
            WHERE id = ?
            """,
            (
                status,
                lead_id
            )
        )

        connection.commit()

    return cursor.rowcount > 0


def delete_lead(lead_id):

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.execute(
            """
            DELETE FROM leads
            WHERE id = ?
            """,
            (lead_id,)
        )

        connection.commit()

    return cursor.rowcount > 0

# Create the database when this module is imported
initialise_database()