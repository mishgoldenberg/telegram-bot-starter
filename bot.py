import os, requests

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"
print("Bot is running. Say hi!")

offset = 0
while True:
    r = requests.get(API + "getUpdates", params={
        "offset": offset, "timeout": 30})
    for u in r.json()["result"]:
        offset = u["update_id"] + 1
        msg = u.get("message", {})
        if "text" in msg:
            requests.post(API + "sendMessage", json={
                "chat_id": msg["chat"]["id"],
                "text": msg["text"]})
