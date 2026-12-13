
import os
from datetime import datetime
from google import genai

# Uses ONLY your 1 free Gemini API key!
GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]

MY_PROFILE = """
Location: Philippines (Global online access)
Goal: Find legitimate daily ways to recover owed money, save on expenses, and build real passive/active income streams (including music royalties/sync licensing, digital products, and online opportunities).
"""

def generate_daily_report():
    client = genai.Client(api_key=GEMINI_API_KEY)
    today = datetime.now().strftime("%B %d, %Y")

    prompt = f"""
    Today is {today}. Act as my automated 24/7 Money & Income Scout.
    Profile: {MY_PROFILE}

    Create a practical, no-nonsense daily action report with 4 sections:
    1. TODAY'S 10-MINUTE MONEY MOVE: One concrete action I can take today to claim owed money, get a rebate/promo, or cut a wasted expense.
    2. LEGITIMATE MUSIC & ROYALTY INCOME IDEA: One real, platform-compliant way to earn royalties or licensing fees from music/audio (e.g., sync licensing libraries, royalty-free stock audio, YouTube Content ID) without violating streaming rules.
    3. GLOBAL & PHILIPPINE ONLINE INCOME OPPORTUNITY: One real, active remote task, bug bounty, affiliate, or digital asset strategy I can work on today.
    4. READY-TO-USE TEMPLATE: A short script, pitch email, or checklist to execute today's top move immediately.
    """

        response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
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
