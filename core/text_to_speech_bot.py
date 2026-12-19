#imports
import telebot
import os
import logging
from gtts import gTTS
from dotenv import load_dotenv
from pathlib import Path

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
    bot.send_message(
        message.chat.id, "Send me a text and i will read it for you in english")
    

@bot.message_handler(func=lambda message: True)
def text_to_speech(message):
    text= message.text
    file_name = "voices/output.mp3"
    output = gTTS(text=text, lang="en",tld='com')
    output.save(file_name)
    bot.send_voice(chat_id=message.chat.id,reply_to_message_id=message.id,voice=open(file_name,"rb"))
    os.remove(file_name)
    
# run the bot
if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()