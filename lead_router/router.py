"""Lead routing rules."""

from __future__ import annotations


def assign_salesperson(extracted: dict) -> str:

    service = extracted.get("service", "").lower()
    urgency = extracted.get("urgency", "").lower()

    budget_text = str(
        extracted.get("budget", "")
    )

    budget = 0

    digits = "".join(
        c for c in budget_text
        if c.isdigit()
    )

    if digits:
        budget = int(digits)

    # High-value website projects
    if budget >= 10000:
        return "Alice"

    # Website work
    if "website" in service:
        return "Alice"

    # SEO work
    if "seo" in service:
        return "Bob"

    # AI / Automation
    if "ai" in service:
        return "Charlie"

    # Urgent leads
    if urgency == "high":
        return "Alice"

    return "General Queue"