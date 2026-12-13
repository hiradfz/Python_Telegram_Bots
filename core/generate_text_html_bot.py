# MarkDown
#*bold text*
#__italic text_
#'inline code'
#[inline URL](https://www.google.com)
#[mention](tg://user?id=USER_ID)

# HTML
#<b>Bold Text</b>
#<i>Italic Text</i>
#<code>Inline Code</code>
#<a href="https://www.google.com">inline URL</a>
#<a href="tg://user?id=USER_ID">mention</a>

#imports
import os
import telebot
import logging
from pathlib import Path
from dotenv import load_dotenv
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

# Define logger and set level
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

# Load env variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / '.env')

# Set up the bot
API_TOKEN = os.environ.get("API_TOKEN")  # Ensure you have set the API_TOKEN in your environment variables
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=["markdown"])
def handle_massage(message):
    bot.send_message(message.chat.id,"*bold test*",parse_mode="Markdown")
    bot.send_message(message.chat.id,"_italic text_",parse_mode="Markdown")
    bot.send_message(message.chat.id,"'inline code'",parse_mode="Markdown")
    bot.send_message(message.chat.id,"[inline URL](https://www.google.com)",parse_mode="Markdown")
    bot.send_message(message.chat.id,"[mention](tg://user?id=USER_ID)",parse_mode="Markdown")

@bot.message_handler(commands=["html"])
def handle_massage(message):
    bot.send_message(message.chat.id,"<b>Bold Text</b>",parse_mode="HTML")
    bot.send_message(message.chat.id,"<i>Italic Text</i>",parse_mode="HTML")
    bot.send_message(message.chat.id,"<code>Inline Code</code>",parse_mode="HTML")
    bot.send_message(message.chat.id,"<a href=\"https://www.google.com\">inline URL</a>",parse_mode="HTML")
    bot.send_message(message.chat.id,"<a href=\"tg://user?id=USER_ID\">mention</a>",parse_mode="HTML")

#run the bot
if __name__ == '__main__':
    logger.info("Bot is polling...")
    bot.infinity_polling()