"""Llama client."""

from __future__ import annotations

import json
import os
import urllib.request
import urllib.error

from prompts import (
    LEAD_EXTRACTION_PROMPT,
    LEAD_SUMMARIZATION_PROMPT,
)


BASE_URL = os.environ.get(
    "LLAMA_URL",
    "http://localhost:11434"
).rstrip("/")

MODEL = os.environ.get(
    "LLAMA_MODEL",
    "llama3.2"
)


def _call_llama(prompt: str, format_json: bool = False):

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
    }

    if format_json:
        payload["format"] = "json"

    request = urllib.request.Request(
        f"{BASE_URL}/api/generate",
        data=json.dumps(payload).encode(),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    with urllib.request.urlopen(request) as response:
        body = json.loads(
            response.read().decode()
        )

    return body["response"]


def extract_lead(lead):

    prompt = LEAD_EXTRACTION_PROMPT.format(
        lead_json=json.dumps(
            lead,
            indent=2,
            ensure_ascii=False
        )
    )

    response = _call_llama(
        prompt,
        format_json=True
    )

    return json.loads(response)


def summarize_lead(extracted):

    prompt = LEAD_SUMMARIZATION_PROMPT.format(
        lead_json=json.dumps(
            extracted,
            indent=2,
            ensure_ascii=False
        )
    )

    response = _call_llama(prompt)

    return response.strip()