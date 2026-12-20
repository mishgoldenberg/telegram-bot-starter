# Offline test for bot.py: no network, no real token. A fake "requests" module answers getUpdates with
# scripted updates (in the shape the Bot API documents) and records every sendMessage call.
# Run: python -B test_offline.py
import os, sys, types, runpy, pathlib

class Stop(Exception): pass

BATCHES = [
    [{"update_id": 500, "message": {"message_id": 1, "chat": {"id": 42, "type": "private"}, "text": "hi"}}],
    [{"update_id": 501, "message": {"message_id": 2, "chat": {"id": 42, "type": "private"}, "sticker": {}}},   # no text: ignored
     {"update_id": 502, "edited_message": {"message_id": 1, "chat": {"id": 42, "type": "private"}, "text": "hey"}},  # not a new message: ignored
     {"update_id": 503, "message": {"message_id": 3, "chat": {"id": 7, "type": "private"}, "text": "hello bot"}}],
    [],   # a long poll that ended with no updates
]
gets, posts = [], []

class Resp:
    def __init__(self, data): self.data = data
    def json(self): return self.data

def get(url, params=None, **kw):
    gets.append((url, dict(params or {})))
    if len(gets) > len(BATCHES): raise Stop
    return Resp({"ok": True, "result": BATCHES[len(gets) - 1]})

def post(url, json=None, **kw):
    posts.append((url, json))
    return Resp({"ok": True, "result": {}})

sys.modules["requests"] = types.SimpleNamespace(get=get, post=post)
os.environ["BOT_TOKEN"] = "123456:TEST-not-a-real-token"
try:
    runpy.run_path(str(pathlib.Path(__file__).with_name("bot.py")), run_name="__main__")
except Stop:
    pass

base = "https://api.telegram.org/bot123456:TEST-not-a-real-token/"
assert [g[0] for g in gets] == [base + "getUpdates"] * 4, gets
assert [g[1]["offset"] for g in gets] == [0, 501, 504, 504], gets        # offset = highest update_id + 1
assert all(g[1]["timeout"] == 30 for g in gets)                          # long polling
assert posts == [(base + "sendMessage", {"chat_id": 42, "text": "hi"}),
                 (base + "sendMessage", {"chat_id": 7, "text": "hello bot"})], posts
print("offline test passed:", len(gets), "getUpdates calls,", len(posts), "replies")
