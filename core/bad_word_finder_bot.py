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

#Adding words you want 
bad_word_list = ["badword1","badword2","badword3"]

warnings = {}

def has_bad_words(text):
    for bad_word in bad_word_list:
        if bad_word in text:
            return True
    return False

@bot.message_handler(func=lambda message:True)
def message_handler(message):
    if str(message.from_user.id) in warnings:
        warnings[str(message.from_user.id)] +=1
    else:
        warnings[str(message.from_user.id)] =1
    
    if warnings[str(message.from_user.id)] > 3:
        bot.kick_chat_member(message.chat.id,message.from_user.id)
        bot.send_message(message.chat.id,f"user {message.from_user.username} has been kicked out because of breaking bad word rule" )
    else:
        bot.reply_to(message,f"please dont use bad words, this is your {warnings[str(message.from_user.id)]} warnings, after third warning you will be kicked out")


if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()