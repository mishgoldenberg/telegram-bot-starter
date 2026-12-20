# Telegram bot starter: your own bot that answers you

A tiny Telegram bot in plain Python. It answers every message you send it. It's the smallest working starting point; from here you can ask an AI to give it a real brain.

**New to this? Start with [TUTORIAL.md](TUTORIAL.md).** It goes step by step with no coding background needed: make a bot with BotFather, get the code from AI or use the one here, and run it.

## Quick start
1. In Telegram, open @BotFather, send `/newbot`, and pick a name and a username ending in `bot`.
2. BotFather gives you a token. Keep it secret: anyone who has it can control your bot. If it leaks, send `/token` to BotFather to get a new one.
3. Install the one library the bot uses:
   ```
   pip install requests
   ```
4. Set the token and run the bot.

   macOS / Linux:
   ```
   export BOT_TOKEN="paste-your-token-here"
   python bot.py
   ```
   Windows PowerShell:
   ```
   $env:BOT_TOKEN = "paste-your-token-here"
   python bot.py
   ```
5. Open your bot in Telegram and say hi. It sends your message back.

The bot only answers while `bot.py` is running, and only messages sent to the bot itself.

## How it works
- `getUpdates` waits for new messages (a long poll).
- `offset = last update_id + 1` makes sure each message is handled only once.
- `sendMessage` replies in the same chat.

`test_offline.py` checks the logic with a fake network, so no real token is needed: `python -B test_offline.py`.

Docs: https://core.telegram.org/bots/tutorial, https://core.telegram.org/bots/api

MIT licence.
