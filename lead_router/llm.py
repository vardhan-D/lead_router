from __future__ import annotations

import json
import os

from dotenv import load_dotenv
from google import genai

from prompts import (
    LEAD_EXTRACTION_PROMPT,
    LEAD_SUMMARY_PROMPT,
)

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-2.5-flash"


def ask_gemini(prompt: str):

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text.strip()


def extract_lead(lead):

    prompt = LEAD_EXTRACTION_PROMPT.format(
        lead=json.dumps(
            lead,
            indent=2
        )
    )

    text = ask_gemini(prompt)

    return json.loads(text)


def summarize_lead(extracted):

    prompt = LEAD_SUMMARY_PROMPT.format(
        lead=json.dumps(
            extracted,
            indent=2
        )
    )

    return ask_gemini(prompt)