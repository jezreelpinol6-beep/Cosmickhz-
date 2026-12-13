import os
from datetime import datetime
from google import genai

GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]

MY_PROFILE = """
Location: Philippines (Global online access)
Goal: Find legitimate daily ways to recover owed money, save on expenses, and build extra income streams.
"""

def generate_daily_report():
    client = genai.Client(api_key=GEMINI_API_KEY)
    today = datetime.now().strftime("%B %d, %Y")

    prompt = f"""
    Today is {today}. Act as my automated 24/7 Money & Income Scout.
    Profile: {MY_PROFILE}

    Create a practical, no-nonsense daily action report with 4 sections:
    1. TODAY'S 10-MINUTE MONEY MOVE: One concrete action I can take today to recover money, save cash, or earn quickly.
    2. LEGITIMATE MUSIC & ROYALTY INCOME IDEA: One real, platform-compliant way to earn from audio, music, or content royalties.
    3. GLOBAL & PHILIPPINE ONLINE INCOME OPPORTUNITY: One real, active remote gig, micro-task, or digital opportunity accessible from the Philippines.
    4. READY-TO-USE TEMPLATE: A short script, pitch email, or checklist to execute one of today's moves immediately.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text

if __name__ == "__main__":
    print("Scouting opportunities...")
    report = generate_daily_report()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M UTC")

    with open("DAILY_REPORT.md", "w", encoding="utf-8") as f:
        f.write(f"# 💰 Daily Money & Income Report\n*Last Updated: {timestamp}*\n\n")
        f.write(report)
    print("Saved to DAILY_REPORT.md!")
