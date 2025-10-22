import requests

url = "http://127.0.0.1:5000/webhook"
headers = {"X-WEBHOOK-TOKEN": "supersecret123"}
data = {
    "user": "09941674165",
    "game": "Bomb Slot",
    "result": "WIN",
    "amount": "11922.00"
}

r = requests.post(url, json=data, headers=headers)
print(r.status_code, r.text)
