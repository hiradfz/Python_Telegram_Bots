#imports 
import telebot
import os
from pathlib import Path
from dotenv import load_dotenv
import logging
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton ,ChatPermissions


#define logger and set level
logger=telebot.logger
telebot.logger.setLevel(logging.INFO)

#load env variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / '.env')  

#set up the bot
API_TOKEN = os.environ.get("API_TOKEN")  # Ensure you have set the API_TOKEN in your environment variables
bot = telebot.TeleBot(API_TOKEN)

"""
ChatPermissions(
    can_send_messages: Any | None = None,
    can_send_media_messages: Any | None = None,
    can_send_audios: Any | None = None,
    can_send_documents: Any | None = None,
    can_send_photos: Any | None = None,
    can_send_videos: Any | None = None,
    can_send_video_notes: Any | None = None,
    can_send_voice_notes: Any | None = None,
    can_send_polls: Any | None = None,
    can_send_other_messages: Any | None = None,
    can_add_web_page_previews: Any | None = None,
    can_change_info: Any | None = None,
    can_invite_users: Any | None = None,
    can_pin_messages: Any | None = None,
    can_manage_topics: Any | None = None,
    **kwargs: Any
)
"""

def is_admin(message):
    chat_id = message.chat.id
    user_id = message.from_user.id
    
    user_info = bot.get_chat_member(chat_id,user_id)
    return user_info.status in ["creator","administrator"]

@bot.message_handler(func=is_admin,commands=["restrict"])
def handle_restriction(message):
    permissions = ChatPermissions(
        can_send_messages =False
    )
    bot.set_chat_permissions(message.chat.id,permissions=permissions)
    bot.delete_message(message.chat.id,message.message.id)
    bot.send_message(message.chat.id,"night mode activated")
    logger.info("applying restriction")
    

@bot.message_handler(func=is_admin,commands=["unrestrict"])
def handle_restriction(message):
    permissions = ChatPermissions(
        can_send_messages =True
    )
    bot.set_chat_permissions(message.chat.id,permissions=permissions)
    bot.delete_message(message.chat.id,message.message.id)
    bot.send_message(message.chat.id,"night mode deactivated")
    logger.info("applying unrestriction")


if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()