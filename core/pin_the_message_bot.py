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

@bot.message_handler(commands=["pin"])
def pin_message_handler(message):
    bot.send_message(message.chat.id,"give me the message you wat to pin")
    bot.register_next_step_handler(message,message_pinner)

def message_pinner(message):
    bot.pin_chat_message(chat_id=message.chat.id, message_id=message.message_id)

if __name__ == '__main__':
    print("Bot is running")
    bot.infinity_polling()