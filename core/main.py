import telebot
import os 


API_TOKEN = os.environ.get('API_TOKEN')  # Ensure you have set the API_TOKEN in your environment variables

bot = telebot.TeleBot(API_TOKEN)


bot.infinity_polling()