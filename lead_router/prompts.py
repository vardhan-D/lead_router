"""Prompt templates."""

LEAD_EXTRACTION_PROMPT = """
You are an expert lead extraction assistant.

Extract information from the lead.

Return ONLY valid JSON.

{{
    "name":"",
    "email":"",
    "phone":"",
    "company":"",
    "service":"",
    "budget":"",
    "urgency":"",
    "timeline":"",
    "pain_points":[],
    "missing_information":[]
}}

Lead:

{lead_json}
"""


LEAD_SUMMARIZATION_PROMPT = """
You are a sales assistant.

Write a concise professional summary of this lead.

Extracted Lead:

{lead_json}

Return ONLY plain text.
"""