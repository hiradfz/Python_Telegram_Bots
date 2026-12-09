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

#define a command handler for the /start command
@bot.message_handler(commands=['start'])
def send_welcome(message):
    logger.info("triggered command")
    markup = InlineKeyboardMarkup()
    button_google = InlineKeyboardButton("Google", url="https://www.google.com")
    button_bing = InlineKeyboardButton("Bing", url="https://www.bing.com")
    button_step1 = InlineKeyboardButton("step 1", callback_data="Step1")
    
    markup.add(button_google, button_bing)
    markup.add(button_step1)

    bot.send_message(message.chat.id, "Welcome! Choose a search engine:", reply_markup=markup)

#define a callback query handler to handle button presses
@bot.callback_query_handler(func=lambda call: True)
def reply_call(call):
    if call.data == "Step1":
        markup = InlineKeyboardMarkup()
        button_step2 = InlineKeyboardButton("Step 2",callback_data="Step2")

        button_cancel = InlineKeyboardButton("Cancel",callback_data="cancel")

        markup.add(button_step2, button_cancel)

        bot.edit_message_text(chat_id=call.message.chat.id,message_id=call.message.message_id,text="Choose your next step:",reply_markup=markup()

        bot.answer_callback_query(call.id)

    elif call.data == "Step2":
        bot.edit_message_text(chat_id=call.message.chat.id,message_id=call.message.message_id,text="Your reference is: 1234567890")

        bot.answer_callback_query(call.id)

    elif call.data == "cancel":
        bot.answer_callback_query(call.id,"Process has been cancelled!",show_alert=True)

        bot.delete_message(chat_id=call.message.chat.id,message_id=call.message.message_id)


#run the bot in infinity loop to listen for incoming messages and handle them accordingly
if __name__ == '__main__':
    logger.info("Bot is running...")
    bot.infinity_polling()