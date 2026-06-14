import requests
import time

TOKEN = "PUT_YOUR_BOT_TOKEN"
CHAT_ID = "PUT_YOUR_CHAT_ID"

def send(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

while True:
    send("🟢 BUY XAUUSD\nEntry: Market\nSL: 10$\nTP: 20$\nConfidence: 80%")
    time.sleep(60)
