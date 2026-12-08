import telebot
import os 
import pprint
from pathlib import Path 
from dotenv import load_dotenv
import json


# Load .env from project directory
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / '.env')

API_TOKEN = os.environ.get("API_TOKEN")  # Ensure you have set the API_TOKEN in your environment variables

bot = telebot.TeleBot(API_TOKEN)

# Handle '/start' and '/help'
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message,"""Hi this is a sample for learning Telegram bots in Python!""")


@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.send_message(message.chat.id, json.dumps(message.chat.__dict__,indent=4,ensure_ascii=False))


if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()
    