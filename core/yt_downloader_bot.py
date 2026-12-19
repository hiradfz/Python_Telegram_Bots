import logging
import os
import threading
import time
import uuid
from pathlib import Path

import requests
import telebot
from telebot import types
import yt_dlp
from dotenv import load_dotenv

# define logger and set level
logger = telebot.logger
telebot.logger.setLevel(logging.INFO)

# load env variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / '.env')

# set up the bot
API_TOKEN = os.environ.get("API_TOKEN")
if not API_TOKEN:
    raise RuntimeError("API_TOKEN not found — create a .env file next to this script.")
bot = telebot.TeleBot(API_TOKEN)

# optional proxy — only if set in .env (socks needs: pip install "requests[socks]")
PROXY_URL = os.environ.get("PROXY_URL")
if PROXY_URL:
    telebot.apihelper.proxy = {"https": PROXY_URL}

OUT = BASE_DIR / "downloads"
OUT.mkdir(exist_ok=True)
sem = threading.Semaphore(2)
JOBS = {}  # job_id -> url

UPLOAD_TIMEOUT = 300   # seconds — big files on slow links need this
UPLOAD_RETRIES = 3

BASE_OPTS = {"outtmpl": str(OUT / "%(id)s.%(ext)s"), "noplaylist": True, "quiet": True}

def get_info(url):
    with yt_dlp.YoutubeDL({"quiet": True, "noplaylist": True}) as ydl:
        return ydl.extract_info(url, download=False)

def download(url, choice):
    opts = dict(BASE_OPTS)
    if choice.startswith("a"):                      # a128 / a320
        opts.update({
            "format": "ba/b",
            "postprocessors": [{"key": "FFmpegExtractAudio",
                                "preferredcodec": "mp3",
                                "preferredquality": choice[1:]}],
        })
    else:                                           # v360 / v480 / v720
        h = choice[1:]
        opts.update({
            "format": f"bv*[height<={h}]+ba/b[height<={h}]",
            "merge_output_format": "mp4",
        })
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=True)
        return Path(info["requested_downloads"][0]["filepath"]), info.get("title", "")

def send_file(send_fn, chat_id, path, **kwargs):
    """Upload with retries — fresh file handle each attempt (why?)"""
    for attempt in range(1, UPLOAD_RETRIES + 1):
        try:
            with path.open("rb") as f:
                return send_fn(chat_id, f, timeout=UPLOAD_TIMEOUT, **kwargs)
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            if attempt == UPLOAD_RETRIES:
                raise
            wait = 5 * attempt
            logger.warning("upload failed (attempt %d/%d), retrying in %ds",
                           attempt, UPLOAD_RETRIES, wait)
            time.sleep(wait)

@bot.message_handler(regexp=r"(youtube\.com|youtu\.be)")
def link(message):
    msg = bot.reply_to(message, "🔎 Getting video info…")
    url = message.text.strip()
    try:
        info = get_info(url)
    except yt_dlp.utils.DownloadError as e:
        bot.edit_message_text(f"Couldn't read link:\n{str(e)[:200]}",
                              message.chat.id, msg.message_id)
        return
    job = uuid.uuid4().hex[:8]
    JOBS[job] = url
    dur = info.get("duration") or 0
    kb = types.InlineKeyboardMarkup()
    kb.row(types.InlineKeyboardButton("🎬 Video (MP4)", callback_data=f"mode:{job}:v"),
           types.InlineKeyboardButton("🎵 Audio (MP3)", callback_data=f"mode:{job}:a"))
    bot.edit_message_text(f"🎞 {info.get('title', '')}\n⏱ {dur//60}:{dur%60:02d}\n\nWhat do you want?",
                          message.chat.id, msg.message_id, reply_markup=kb)

@bot.callback_query_handler(func=lambda c: c.data.startswith("mode:"))
def mode(call):
    _, job, m = call.data.split(":")
    bot.answer_callback_query(call.id)
    if job not in JOBS:
        bot.edit_message_text("Menu expired — send the link again.",
                              call.message.chat.id, call.message.message_id)
        return
    buttons = ([("360p", "v360"), ("480p", "v480"), ("720p", "v720")] if m == "v"
               else [("128 kbps", "a128"), ("320 kbps", "a320")])
    kb = types.InlineKeyboardMarkup()
    kb.row(*[types.InlineKeyboardButton(t, callback_data=f"dl:{job}:{c}") for t, c in buttons])
    bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=kb)

@bot.callback_query_handler(func=lambda c: c.data.startswith("dl:"))
def dl(call):
    _, job, choice = call.data.split(":")
    bot.answer_callback_query(call.id, "Download started…")
    if job not in JOBS:
        bot.edit_message_text("Menu expired — send the link again.",
                              call.message.chat.id, call.message.message_id)
        return
    url = JOBS.pop(job)
    chat_id, mid = call.message.chat.id, call.message.message_id
    bot.edit_message_text("⏳ Downloading…", chat_id, mid)
    path = None
    try:
        with sem:
            path, title = download(url, choice)
        size_mb = path.stat().st_size // (1024 * 1024)
        if size_mb >= 49:
            bot.edit_message_text(f"File is {size_mb}MB — over Telegram's 50MB bot limit. "
                                  "Send the link again and pick a lower quality.", chat_id, mid)
            return
        bot.edit_message_text("📤 Uploading…", chat_id, mid)
        if choice.startswith("a"):
            send_file(bot.send_audio, chat_id, path, title=title)
        else:
            send_file(bot.send_video, chat_id, path, caption=title, supports_streaming=True)
        bot.delete_message(chat_id, mid)
    except yt_dlp.utils.DownloadError as e:
        bot.edit_message_text(f"Failed:\n{str(e)[:200]}", chat_id, mid)
    except Exception:
        logger.exception("unexpected error")
        bot.edit_message_text("Something went wrong — try again, or pick a lower quality.",
                              chat_id, mid)   # the bug in your version: user was never told
    finally:
        if path:
            path.unlink(missing_ok=True)

# run the bot
if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling(skip_pending=True)  # ignore messages queued while offline