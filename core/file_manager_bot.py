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

@bot.message_handler(commands=['test_voice'])
def send_voive_file(message):
    voice_file=open("/home/hiradfz/python_projects/Python_Telegram_Bots/test/file_example_MP3_700KB.mp3", "rb")
    bot.send_chat_action(message.chat.id,action='upload_voice')
    bot.send_voice(message.chat.id, voice_file)

@bot.message_handler(commands=['test_video'])
def send_video_file(message):
    bot.send_chat_action(message.chat.id,action='upload_video')
    bot.send_video(message.chat.id, open("/home/hiradfz/python_projects/Python_Telegram_Bots/test/file_example_MP4_480_1_5MG.mp4", "rb"))

@bot.message_handler(commands=['test_document'])
def send_document_file(message):
    bot.send_chat_action(message.chat.id,action='upload_document')
    bot.send_document(message.chat.id, open("/home/hiradfz/python_projects/Python_Telegram_Bots/test/file-sample_150kB.pdf", "rb"))

@bot.message_handler(commands=['test_photo'])
def send_photo_file(message):
    bot.send_chat_action(message.chat.id,action='upload_photo')
    bot.send_document(message.chat.id, open("/home/hiradfz/python_projects/Python_Telegram_Bots/test/file_example_JPG_100kB.jpg", "rb"))
    bot.send_photo(message.chat.id, open("/home/hiradfz/python_projects/Python_Telegram_Bots/test/file_example_JPG_100kB.jpg", "rb"))

if __name__ == '__main__':
    logger.info("Bot is polling...")
    bot.infinity_polling()