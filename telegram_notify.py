import os
import requests
from dotenv import load_dotenv
from pathlib import Path

ENV_PATH = Path(__file__).resolve().parent / ".env"
print("✅ ENV PATH:", ENV_PATH)
print("✅ ENV EXISTS:", ENV_PATH.exists())

load_dotenv(dotenv_path=ENV_PATH)

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

print("✅ BOT_TOKEN READ:", BOT_TOKEN)
print("✅ CHAT_ID READ:", CHAT_ID)

def send_telegram_alert(message: str):
    print("✅ Telegram Debug -> token:", BOT_TOKEN)
    print("✅ Telegram Debug -> chat_id:", CHAT_ID)

    if not BOT_TOKEN or not CHAT_ID:
        print("⚠️ Telegram token/chat_id missing")
        return False

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}

    try:
        res = requests.post(url, json=payload, timeout=10)
        print("✅ Telegram Debug -> status:", res.status_code)
        print("✅ Telegram Debug -> response:", res.text)
        return res.status_code == 200
    except Exception as e:
        print("❌ Telegram Exception:", e)
        return False
