#imports
import telebot
import os
from pathlib import Path
from dotenv import load_dotenv
import logging
from telebot.types import InlineQueryResultArticle,InputTextMessageContent

#define logger and set level
logger=telebot.logger
telebot.logger.setLevel(logging.INFO)

#load env variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / '.env')
API_TOKEN = os.environ.get("API_TOKEN")  # Ensure you have set the API_TOKEN in your environment variables

#set up the bot
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, "hi this is a sample for learning telegram bot in python")

@bot.inline_handler(func=lambda query: len(query.query)>0)
def query_handler(query):
    logger.info(query)
    results=[]
    results.append(
        InlineQueryResultArticle(
            id='1',
            title='This is a test',
            input_message_content=InputTextMessageContent('this is a respons'),
            description='this is a description'
        )
    )
    results.append(
        InlineQueryResultArticle(
            id='2',
            title='Join the bot',
            input_message_content=InputTextMessageContent(message_text='Join the bot'),
            url="https://t.me/my_python_testt_bot"
        )
    )   
    bot.answer_inline_query(query.id,results,cache_time=0)

#start the bot
if __name__ == '__main__':
    logger.info("Bot is polling...")
    bot.infinity_polling()