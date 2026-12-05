import telebot
from pathlib import Path
from dotenv import load_dotenv
import os
import logging
import json


#logger configuration
logger=telebot.logger
telebot.logger.setLevel(logging.WARNING)

#load environment variables from .env file
BASE_DIR=Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR/'.env')
API_TOKEN=os.environ.get("API_TOKEN")

bot=telebot.TeleBot(API_TOKEN)


@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    logger.info("triggered welcome")
    bot.reply_to(message, """Hi this is a sample for learning telegram bot in python""")

if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()