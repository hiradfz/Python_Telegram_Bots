#import necessary libraries
import telebot
from pathlib import Path
from dotenv import load_dotenv
import os
import logging

#logger configuration
logger=telebot.logger
telebot.logger.setLevel(logging.INFO)  # Outputs debug messages to console.


# Load environment variables from .env file

BASE_DIR=Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / '.env')

API_TOKEN=os.environ.get("API_TOKEN")

bot = telebot.TeleBot(API_TOKEN)



# Handle '/start' and '/help' commands
@bot.message_handler(commands=["start", "help"])
def send_welcome(message):
    bot.send_message(message.chat.id, "Welcome! I am your friendly bot. How can I assist you today?")


# Handle '/setname' command
@bot.message_handler(commands=["setname"])
def setup_name(message):
    bot.send_message(message.chat.id, "Please enter your first name:")
    bot.register_next_step_handler(message,assign_first_name)

#assign first name 
def assign_first_name(message,*args,**kwargs):
    first_name=message.text
    bot.send_message(message.chat.id,"what is your last name?")
    bot.register_next_step_handler(message,assign_last_name,first_name)

#assign last name
def assign_last_name(message,first_name):
    last_name=message.text
    bot.send_message(message.chat.id,f"welcome {first_name} {last_name} to my bot!")

# Start the bot
if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()