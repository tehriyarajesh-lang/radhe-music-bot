import os
from pyrogram import Client, filters
from yt_dlp import YoutubeDL

BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
API_ID = 2040
API_HASH = "b18470....(default hash)"

app = Client(
    "music_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

YDL_OPTS = {
    "format": "bestaudio/best",
    "noplaylist": True,
    "quiet": True
}

@app.on_message(filters
