import smtplib
from email.message import EmailMessage

from config import EMAIL, APP_PASSWORD


SALES_EMAILS = {
    "Alice": EMAIL,
    "Bob": EMAIL,
    "Charlie": EMAIL,
    "General Queue": EMAIL,
}


def notify_salesperson(assigned_to, extracted, summary):

    recipient = SALES_EMAILS.get(assigned_to, EMAIL)

    message = EmailMessage()

    message["Subject"] = "New Lead Assigned"

    message["From"] = EMAIL

    message["To"] = recipient

    message.set_content(
        f"""
A new lead has been assigned to you.

Name: {extracted.get("name")}
Service: {extracted.get("service")}
Budget: {extracted.get("budget")}
Urgency: {extracted.get("urgency")}

Summary:

{summary}
"""
    )

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:

        smtp.starttls()

        smtp.login(EMAIL, APP_PASSWORD)

        smtp.send_message(message)

    print("Email sent successfully.")