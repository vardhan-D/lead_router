from __future__ import annotations

import json
import os
import sqlite3
import urllib.request
from pathlib import Path

DATABASE_PATH = Path(
    os.environ.get(
        "LEADS_DATABASE",
        Path(__file__).with_name("leads.db")
    )
)


def get_lead_context(lead_id: int):

    with sqlite3.connect(DATABASE_PATH) as conn:

        conn.row_factory = sqlite3.Row

        row = conn.execute(
            """
            SELECT *
            FROM leads
            WHERE id=?
            """,
            (lead_id,)
        ).fetchone()

    if row is None:
        raise RuntimeError("Lead not found")

    return dict(row)


def ask_ai(lead_id: int, question: str):

    lead = get_lead_context(lead_id)

    raw_lead = json.loads(lead["raw_lead"])
    extracted = json.loads(lead["extracted_lead"])

    prompt = f"""
You are an expert sales assistant.

Answer ONLY using the information below.

Raw Lead:
{json.dumps(raw_lead, indent=2)}

Extracted Information:
{json.dumps(extracted, indent=2)}

Lead Summary:
{lead["summary"]}

Question:
{question}

Rules:
- Answer naturally.
- Do not repeat the whole summary unless the user explicitly asks.
- If asked for budget, answer only the budget.
- If asked for email, answer only the email.
- If asked for service, answer only the service.
- If asked something not present, say "I don't know."

Keep answers under 80 words.
"""

    payload = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    }

    req = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )

    response = urllib.request.urlopen(req)

    data = json.loads(response.read())

    return data["response"].strip()