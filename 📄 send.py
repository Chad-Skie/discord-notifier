import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

def send_to_discord(message):
    url = "http://127.0.0.1:5000/webhook"  # local Flask server mo
    headers = {
        "Content-Type": "application/json",
        "X-WEBHOOK-TOKEN": WEBHOOK_SECRET
    }
    data = {"test": message}
    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        print("✅ Sent to Discord successfully!")
    else:
        print("❌ Error:", response.text)

if __name__ == "__main__":
    msg = input("Enter message to send: ")
    send_to_discord(msg)
