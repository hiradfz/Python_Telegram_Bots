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

@bot.message_handler(func=lambda message:message.chat.type in ["group", "supergroup"])
def handle_message(message):   
    logger.info("group triggered")


@bot.message_handler(func=lambda message:message.chat.type in ["private"])
def handle_message(message):   
    logger.info("private triggered")

if __name__ == '__main__':
    print('Bot is running...')
    bot.polling()
