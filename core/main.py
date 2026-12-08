import telebot
import os 


API_TOKEN = os.environ.get('API_TOKEN')  # Ensure you have set the API_TOKEN in your environment variables

bot = telebot.TeleBot(API_TOKEN)

if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()