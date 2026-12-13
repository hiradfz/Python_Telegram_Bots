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

@bot.message_handler(commands=['start'])
def send_welcome(message):
    #logger.info(message.__dict__)
    bot.send_message(message.chat.id, "hi this is a sample for learning telegram bot in python")

@bot.message_handler(commands=['upload_test'])
def send_document_file(message):
    markup=InlineKeyboardMarkup()
    like_button=InlineKeyboardButton("Like",callback_data="like")
    dislike_button=InlineKeyboardButton("Dislike",callback_data="dislike")
    markup.add(like_button,dislike_button)
    bot.send_video(message.chat.id,"[video file_id]",caption="this is a test video",reply_markup=markup)

@bot.message_handler(content_types=['document',"video","audio","photo","voice"])
def check_id(message):
    logger.info(message.__dict__)


if __name__ == '__main__':
    logger.info("Bot is polling...")
    bot.infinity_polling()