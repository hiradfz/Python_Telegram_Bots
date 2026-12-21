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


#Put Your Channel ID here
#If the channel is private you can find chat Id by forward a message to @chatiDrobot  and copy it from the link in the message.
#If the channel is public, you can find chat Id by typing /id command in the channel and copy it from the link in the message.
CHANNEL_ID = os.environ.get('CHANNEL_ID') # Ensure you have set the CHANNEL_ID in your environment variables


bot.send_message(CHANNEL_ID,"Your text")

#run the bot
#if __name__ == '__main__':
#    print("Bot is running...")
#    bot.infinity_polling()