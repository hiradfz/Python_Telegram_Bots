#imports
import os
import telebot
import logging
from pathlib import Path
from dotenv import load_dotenv
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup
import requests

# Define logger and set level
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

# Load env variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / '.env')


if not os.path.exists("downloads"):
    os.makedirs("downloads")

# Set up the bot
API_TOKEN = os.environ.get("API_TOKEN")  # Ensure you have set the API_TOKEN in your environment variables
bot = telebot.TeleBot(API_TOKEN)

DOWNLOAD_DIR = "downloads/"

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(
        message.chat.id, "Give me a valid url for a file and i will download and upload it here for you")


def download_file(url):
    local_filename = url.split('/')[-1]
    file_path = DOWNLOAD_DIR + local_filename
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(file_path, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
    return file_path


@bot.message_handler(func=lambda message: True)
def download_file_url(message):
    logger.info(message.text)
    url = message.text
    try:
        file_path = download_file(url)
        bot.send_document(chat_id=message.chat.id, reply_to_message_id=message.id, document=open(
            file_path, "rb"), caption="file downloaded successfully, ENJOY!")
        os.remove(file_path)
    except:
        bot.reply_to(message, text="problem downloading the requested file")


#run the program
if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()