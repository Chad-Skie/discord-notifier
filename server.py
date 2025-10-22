from flask import Flask, request, jsonify
import os
import requests
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")
SERVER_HOST = os.getenv("SERVER_HOST", "0.0.0.0")
SERVER_PORT = int(os.getenv("SERVER_PORT", 5000))

app = Flask(__name__)

def send_to_discord(message):
    data = {"content": message}
    r = requests.post(DISCORD_WEBHOOK, json=data)
    return r.status_code

@app.route("/webhook", methods=["POST"])
def webhook():
    token = request.headers.get("X-WEBHOOK-TOKEN")
    if token != WEBHOOK_SECRET:
        return jsonify({"error": "unauthorized"}), 401

    jsondata = request.get_json()
    message = f"New data received at {datetime.now()}:\n{jsondata}"
    send_to_discord(message)

    return jsonify({"status": "sent to discord"}), 200

if __name__ == "__main__":
    app.run(host=SERVER_HOST, port=SERVER_PORT)
