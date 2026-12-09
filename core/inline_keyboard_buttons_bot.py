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

#define a command handler for the /start command
@bot.message_handler(commands=['start'])
def send_welcome(message):
    logger.info("triggered command")
    markup = InlineKeyboardMarkup()
    button_google = InlineKeyboardButton("Google", url="https://www.google.com")
    button_bing = InlineKeyboardButton("Bing", url="https://www.bing.com")

    test_button = InlineKeyboardButton("Test", callback_data="test")
    markup.add(test_button)
    
    markup.add(button_google, button_bing)
    bot.send_message(message.chat.id, "Welcome! Choose a search engine:", reply_markup=markup)

#define a callback query handler to handle button presses
@bot.callback_query_handler(func=lambda call: True)
def reply_call(call):
    #logger.info(call.__dict__)
    if call.data == "test":
        bot.answer_callback_query(call.id, "You pressed the Test button!")
        bot.send_message(call.message.chat.id, "You pressed the Test button!")

#run the bot in infinity loop to listen for incoming messages and handle them accordingly
if __name__ == '__main__':
    logger.info("Bot is running...")
    bot.infinity_polling()