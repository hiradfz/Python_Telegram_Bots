#imports
import os
from dotenv import load_dotenv
from pathlib import Path
import telebot
from telebot.types import InlineKeyboardButton,InlineKeyboardMarkup
import logging
import csv
import uuid


#define logger and set level
logger=telebot.logger
telebot.logger.setLevel(logging.INFO)

#load env variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / '.env')  

#define bot token
API_TOKEN = os.environ.get("API_TOKEN")  # Ensure you have set the API_TOKEN in your environment variables

#set up the bot
bot = telebot.TeleBot(API_TOKEN)

#Databse CSV

CSV_FILE = BASE_DIR / "tickets.csv"

CSV_HEADERS = ["ticket_id","user_id","username","first_name","message","created_at"
]

if not CSV_FILE.exists():
    with open(CSV_FILE,"w",newline="",encoding="utf-8-sig") as file:

        writer = csv.DictWriter(file,fieldnames=CSV_HEADERS)

        writer.writeheader()
       

# User States

user_states = {}

# Main Menu

def main_menu():

    markup = InlineKeyboardMarkup(row_width=1)

    btn_info = InlineKeyboardButton("اطلاعات ربات",callback_data="info")

    btn_report = InlineKeyboardButton(
        "📝 ثبت مشکل",
        callback_data="report"
    )

    markup.add(btn_info, btn_report)

    return markup

# -------------------------
# Start Command
# -------------------------

@bot.message_handler(commands=["start"])
def start(message):

    user_id = message.from_user.id

    user_states.pop(user_id, None)

    bot.send_message(
        message.chat.id,
        "سلام 👋\n"
        "به ربات خوش آمدید.\n\n"
        "لطفاً یکی از گزینه‌ها را انتخاب کنید:",
        reply_markup=main_menu()
    )

# -------------------------
# Callback Handler
# -------------------------

@bot.callback_query_handler(
    func=lambda call: True
)
def callback_handler(call):

    user_id = call.from_user.id

    chat_id = call.message.chat.id

    data = call.data

    bot.answer_callback_query(call.id)

    # ---------------------
    # Info Button
    # ---------------------

    if data == "info":

        user_states.pop(user_id, None)

        bot.send_message(
            chat_id,
            "ℹ️ اطلاعات ربات\n\n"
            "این ربات برای ثبت و پیگیری مشکلات کاربران "
            "طراحی شده است.\n\n"
            "برای ثبت مشکل از منوی اصلی استفاده کنید.",
            reply_markup=main_menu()
        )

    # ---------------------
    # Report Button
    # ---------------------

    elif data == "report":

        user_states[user_id] = "waiting_for_report"

        markup = InlineKeyboardMarkup()

        btn_cancel = InlineKeyboardButton(
            "❌ لغو",
            callback_data="cancel"
        )

        markup.add(btn_cancel)

        bot.send_message(
            chat_id,
            "📝 لطفاً مشکل خود را به صورت یک پیام متنی ارسال کنید.\n\n"
            "پس از ثبت، کد پیگیری دریافت خواهید کرد.",
            reply_markup=markup
        )

    # ---------------------
    # Cancel Button
    # ---------------------

    elif data == "cancel":

        user_states.pop(user_id, None)

        bot.send_message(
            chat_id,
            "عملیات لغو شد.",
            reply_markup=main_menu()
        )

    else:

        bot.send_message(
            chat_id,
            "گزینه نامعتبر است.",
            reply_markup=main_menu()
        )

# -------------------------
# Receive User Report
# -------------------------

@bot.message_handler(
    content_types=["text"],
    func=lambda message: not message.text.startswith("/")
)
def receive_report(message):

    user_id = message.from_user.id

    chat_id = message.chat.id

    # Check User State

    if user_states.get(user_id) != "waiting_for_report":

        bot.send_message(
            chat_id,
            "برای شروع از دستور /start استفاده کنید."
        )

        return

    report_text = message.text.strip()

    if not report_text:

        bot.send_message(
            chat_id,
            "متن مشکل نمی‌تواند خالی باشد."
        )

        return

    # Generate Ticket ID

    ticket_id = uuid.uuid4().hex[:8].upper()

    # User Information

    username = message.from_user.username or ""

    first_name = message.from_user.first_name or ""

    created_at = datetime.now().astimezone().isoformat(
        timespec="seconds"
    )

    # Save CSV

    with open(
        CSV_FILE,
        "a",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=CSV_HEADERS
        )

        writer.writerow({
            "ticket_id": ticket_id,
            "user_id": user_id,
            "username": username,
            "first_name": first_name,
            "message": report_text,
            "created_at": created_at
        })

    # Reset User State

    user_states.pop(user_id, None)

    # Confirmation

    bot.send_message(
        chat_id,
        f"✅ مشکل شما ثبت شد.\n\n"
        f"کد پیگیری: {ticket_id}\n\n"
        "برای پیگیری، این کد را نگه دارید.",
        reply_markup=main_menu()
    )

    # Notify Admin

    if ADMIN_ID:

        admin_text = (
            "📩 گزارش جدید\n\n"
            f"Ticket: {ticket_id}\n"
            f"User ID: {user_id}\n"
            f"Username: @{username if username else 'ندارد'}\n"
            f"Name: {first_name}\n\n"
            f"Message:\n{report_text}"
        )

        try:

            bot.send_message(
                ADMIN_ID,
                admin_text
            )

        except Exception as error:

            logger.error(
                "Admin notification failed: %s",
                error
            )

# -------------------------
# Polling
# -------------------------

logger.info("Bot started")

bot.infinity_polling(
    skip_pending=True
)
