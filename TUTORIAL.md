# Make your own Telegram bot (no coding experience needed)

This is the tutorial from the "your own Telegram bot" reel. By the end, you'll have a bot in Telegram that answers
every message it gets with the same text. It's a small first bot that you can grow later.

You need:
- Telegram on your phone or computer
- A computer (Windows or Mac) to run the bot
- An AI chat assistant to write the code (any of them will do)

It takes about 15 to 30 minutes the first time, mostly to install Python.

---

## Step 1: Make the bot in Telegram (BotFather)

BotFather is Telegram's own bot for making bots.

1. In Telegram, search for **@BotFather**. Check that the username is exactly `@BotFather`.
2. Tap **Start**, then send: `/newbot`
3. BotFather asks for a **name**. This is what people see in chats, for example `Pixel Echo`.
4. Next it asks for a **username**. The username has to end in `bot`, like `pixel_echo_bot` or `PixelEchoBot`.
   It can be 5 to 32 characters and use only English letters, numbers and `_`. You can't change it later, so pick carefully.
   If the name is taken, try another one.
5. BotFather replies with a **token**. It looks something like `123456789:AAH...` (a number, a colon, then a long string of letters and numbers).

## Step 2: Keep the token secret

The token is the key to your bot. **Anyone who has it can control your bot.**

- Don't post it, screenshot it or send it to anyone.
- Don't paste it into the code. In Step 5 you'll give it to the bot a safer way.
- If it ever leaks, send `/token` to BotFather to get a new one. The old one stops working.

## Step 3: Ask AI to write the bot's brain

The "brain" is a short Python file. Open your AI assistant and paste this prompt:

```
Write a Telegram bot in Python called bot.py for a complete beginner.
- Use only the "requests" package (no other bot libraries).
- Read the bot token from an environment variable called BOT_TOKEN. Never put the token in the code.
- Use getUpdates with long polling (timeout 30) and keep track of the offset,
  so the same message is never handled twice.
- When someone sends a text message, reply with the same text using sendMessage.
- Print "Bot is running. Say hi!" when it starts.
Keep it as short and simple as possible, and explain in plain words how to run it.
```

Save the answer as a file called **bot.py** in a new folder, for example `Documents\mybot` (Windows) or `Documents/mybot` (Mac).
To save it, open a plain text editor (Notepad on Windows, TextEdit on Mac set to "Make Plain Text"), paste the code
and save it as `bot.py`. Make sure the file isn't called `bot.py.txt`.

The exact file from the reel, `bot.py`, comes with this tutorial. You can use it instead.

Never paste your token into the AI chat. The code doesn't need it. You'll add the token in Step 5.

## Step 4: Install Python

**Windows**
1. Go to python.org, open Downloads and get the latest Python 3 for Windows.
2. Run the installer. On the first screen, **tick "Add python.exe to PATH"**, then click Install Now.

**Mac**
1. Go to python.org, open Downloads and get the latest Python 3 for macOS.
2. Open the downloaded file and follow the installer.

Then install the one package the bot uses. Open a terminal:
- Windows: press Start, type **PowerShell**, open it.
- Mac: press Cmd + Space, type **Terminal**, open it.

Type this and press Enter:

```
pip install requests
```

(On a Mac, if `pip` isn't found, use `pip3 install requests`.)

## Step 5: Give the bot its token (the BOT_TOKEN environment variable)

An environment variable is a value that the terminal hands to the program while it runs. This keeps the token out of the file.

In the same terminal window, go to the bot's folder first:

```
cd Documents/mybot
```

Then paste your token in place of `paste-your-token-here`:

**Windows (PowerShell)**
```
$env:BOT_TOKEN = "paste-your-token-here"
```

**Mac (Terminal)**
```
export BOT_TOKEN="paste-your-token-here"
```

This only lasts while this terminal window is open. If you close it, do this step again next time.

## Step 6: Run it

In the same window:

**Windows**
```
python bot.py
```

**Mac**
```
python3 bot.py
```

You should see: `Bot is running. Say hi!`

Now open your bot in Telegram (search for its username), tap **Start** and say hi. It answers with the same message.

The bot only answers while this window stays open and your computer stays on. To stop it, click the window and press **Ctrl + C**.

---

## If something goes wrong

- **"python is not recognized"** (Windows): Python wasn't added to PATH. Run the installer again and tick "Add python.exe to PATH".
- **"No module named requests"**: run `pip install requests` (or `pip3 install requests` on a Mac) again.
- **KeyError: 'BOT_TOKEN'**: the token isn't set in this window. Do Step 5 again in the same window you run the bot from.
- **KeyError: 'result'**: the token is wrong. Copy it again from BotFather (or send `/token` there to get a new one).
- **The bot doesn't answer**: check that the window still says the bot is running, and that you're messaging the right username.
- Stuck? Paste the exact error message into your AI assistant (but never your token) and ask what to do.

## What next?

Ask your AI to add one thing at a time:
- **Buttons** under a message (Telegram calls them inline keyboards)
- **Commands** like `/start` and `/help`
- A whole **Mini App**: a small app that opens right inside Telegram

Official docs: https://core.telegram.org/bots/tutorial and https://core.telegram.org/bots/features
