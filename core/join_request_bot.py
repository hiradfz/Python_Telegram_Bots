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


@bot.chat_join_request_handler()
def join_request_handler(request):
    logger.info(request)
    bot.approve_chat_join_request(request.chat.id,request.from_user.id)


@bot.message_handler(content_types=["new_chat_members"])
def handle_new_chat_member(message):
    logger.info(f"New chat member: {message.new_chat_member.first_name}")
    bot.send_message(message.chat.id,f"Welcome to our group! {message.from_user.username}")


#running the bot
if __name__ == '__main__':
    print("Bot is running")
    bot.infinity_polling()