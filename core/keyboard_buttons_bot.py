#import necessary libraries
import telebot
from pathlib import Path
from dotenv import load_dotenv
import os
import logging
from telebot.types import ReplyKeyboardMarkup, KeyboardButton


#logger configuration
logger=telebot.logger
telebot.logger.setLevel(logging.INFO)  # Outputs debug messages to console.


# Load environment variables from .env file

BASE_DIR=Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / '.env')

API_TOKEN=os.environ.get("API_TOKEN")

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=["start"])
def send_welcome(message):
    logger.info("triggered welcome")
    markup = ReplyKeyboardMarkup(resize_keyboard=True,input_field_placeholder="Choose an option",one_time_keyboard=True)
    markup.add(KeyboardButton("help"),KeyboardButton("about"))
    bot.send_message(message.chat.id, "Welcome! I am your friendly bot. How can I assist you today?", reply_markup=markup)


@bot.message_handler(func=lambda message: message.text.lower() == "help")
def send_help(message):
    bot.send_message(message.chat.id,"""what is wrong?""")


@bot.message_handler(func=lambda message: message.text.lower() == "about")
def send_about(message):
    bot.send_message(message.chat.id,"""this is a test bot to demonstrate usage of telegram in python""")

if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()
