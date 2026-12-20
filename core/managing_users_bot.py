#imports 
import telebot
import os
from pathlib import Path
from dotenv import load_dotenv
import logging
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


#define logger and set level
logger=telebot.logger
telebot.logger.setLevel(logging.INFO)

#load env variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / '.env')  

#set up the bot
API_TOKEN = os.environ.get("API_TOKEN")  # Ensure you have set the API_TOKEN in your environment variables
bot = telebot.TeleBot(API_TOKEN)


# get_chat_administrators(chat_id): Returns a list of administrators in a chat.
# get_chat_member(chat_id, user_id): Returns information about a member of a chat.
# get_chat_members_count(chat_id): Returns the number of members in a chat.

#Get admins list
@bot.message_handler(commands=['admins'])
def list_admins(message):
    try:
        admins = bot.get_chat_administrators(message.chat.id)
        admin_list = [f"{admin.user.first_name} ({admin.user.username})" for admin in admins]
        bot.send_message(message.chat.id, "List of Admins:\n" + "\n".join(admin_list))
    except Exception as e:
        bot.send_message(message.chat.id, f"Failed to get admin list: {e}")

#Get users info
@bot.message_handler(commands=['userinfo'])
def user_info(message):
    user = message.from_user
    user_info = (
        f"User Info:\n"
        f"ID: {user.id}\n"
        f"First Name: {user.first_name}\n"
        f"Last Name: {user.last_name}\n"
        f"Username: {user.username}\n"
        f"Language Code: {user.language_code}"
    )
    bot.send_message(message.chat.id, user_info)


#Get user info by ID
@bot.message_handler(commands=['getuser'])
def get_user_info(message):
    try:
        user_id = int(message.text.split()[1])  # فرض کنید ID کاربر را بعد از دستور وارد می‌کنند
        user = bot.get_chat_member(message.chat.id, user_id).user
        user_info = (
            f"User Info:\n"
            f"ID: {user.id}\n"
            f"First Name: {user.first_name}\n"
            f"Last Name: {user.last_name}\n"
            f"Username: {user.username}\n"
            f"Language Code: {user.language_code}"
        )
        bot.send_message(message.chat.id, user_info)
    except Exception as e:
        bot.send_message(message.chat.id, f"Failed to get user info: {e}")   


if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()