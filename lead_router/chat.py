from __future__ import annotations

from google import genai
from dotenv import load_dotenv
import os
import json
import sqlite3
from pathlib import Path

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

DATABASE_PATH = Path("leads.db")


def get_lead_context(lead_id):

    with sqlite3.connect(DATABASE_PATH) as conn:

        conn.row_factory = sqlite3.Row

        row = conn.execute(
            "SELECT * FROM leads WHERE id=?",
            (lead_id,)
        ).fetchone()

    return dict(row)


def ask_ai(lead_id, question):

    lead = get_lead_context(lead_id)

    prompt = f"""
You are an expert sales assistant.

Lead:

{json.dumps(lead, indent=2)}

Question:

{question}

Answer only using the lead.
If you don't know, say so.

Keep the answer under 150 words.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt
    )

    return response.text.strip()