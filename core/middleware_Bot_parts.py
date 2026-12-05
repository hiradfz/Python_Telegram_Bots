import telebot
from telebot import apihelper
import os
import json
from pathlib import Path
from dotenv import load_dotenv


# Enable middleware in the TeleBot instance
apihelper.ENABLE_MIDDLEWARE = True  

# Load environment variables from .env file
BASE_DIR= Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / '.env')
API_TOKEN = os.environ.get("API_TOKEN")  # Ensure you have set the API_TOKEN in your environment variables

bot = telebot.TeleBot(API_TOKEN)

# Handle '/start' and '/help' commands
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Hi this is a sample for learning Telegram bots in Python!")


@bot.middleware_handler(update_types=['message'])
def modify_message(bot_instance, message):
    # modifying the message before it reaches any other handler
    message.another_text=message.text + ':changed'


@bot.message_handler(func=lambda message: True)
def send_welcome(message):
    bot.reply_to(message, message.another_text)





if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()
    