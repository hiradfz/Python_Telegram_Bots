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
#    pprint.pprint(message.chat.__dict__,width=4)
#    bot.reply_to(message, "Welcome! I am your friendly bot. How can I assist you today?")
    bot.send_message(message.chat.id, json.dumps(message.chat.__dict__,indent=4,ensure_ascii=False))



# This function checks if the message text is 'hello'
def check_hello(message):
    return message.text == 'hello'

# Handles all messages for which the lambda function returns True.
@bot.message_handler(func=check_hello)
def handle_text_doc(message):
    print("triggered hello")



@bot.message_handler(func=lambda message: True)  # This will handle all messages
def handle_text(message):
    print("triggered")


if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()
    
    