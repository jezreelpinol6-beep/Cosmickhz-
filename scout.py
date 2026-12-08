import os
import smtplib
from email.message import EmailMessage
from datetime import datetime
from openai import OpenAI

# 1. Load your secret keys from GitHub Secrets (never type them directly here!)
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]
EMAIL_SENDER = os.environ["EMAIL_SENDER"]       # Your Gmail address
EMAIL_PASSWORD = os.environ["EMAIL_PASSWORD"]   # Your Gmail App Password
EMAIL_RECEIVER = os.environ["EMAIL_RECEIVER"]   # Where to send the daily report

# 2. Customize your personal details here (NO sensitive IDs or passwords!)
MY_PROFILE = """
Name: [Your Full Name]
Countries/States I've Lived In: Philippines, [Add any US states or other countries]
Subscriptions & Bills I Currently Pay: [e.g., Netflix, Spotify, Gym, Cloud Storage]
Notes: Check for unclaimed property portals, active class-action rebates, unused digital credits, and high-value freelance/bug-bounty/promo opportunities.
"""

def find_money():
    client = OpenAI(api_key=OPENAI_API_KEY)
    today = datetime.now().strftime("%B %d, %Y")

    prompt = f"""
    Today is {today}. Act as an automated Daily Money Scout.
    Based on this profile:
    {MY_PROFILE}

    Give me a short, actionable daily report with:
    1. TOP DAILY MOVE: One specific, legitimate action I can take today (under 10 minutes) to claim owed money, get a rebate, or cancel an unused expense.
    2. UNCLAIMED FUNDS CHECKLIST: Direct official government/registry portals I should check for the locations listed.
    3. READY-TO-SEND DRAFT: If a cancellation or refund email is needed, write the exact message for me to copy-paste.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )
    return response.choices[0].message.content

def send_email(report_text):
    msg = EmailMessage()
    msg["Subject"] = f"💰 Daily Money Scout Report - {datetime.now().strftime('%Y-%m-%d')}"
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER
    msg.set_content(report_text)

    # Connects to Gmail SMTP to deliver your daily report
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL_SENDER, EMAIL_PASSWORD)
        smtp.send_message(msg)

if __name__ == "__main__":
    print("Running Daily Money Scout...")
    report = find_money()
    send_email(report)
    print("Report emailed successfully!")
