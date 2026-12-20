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


### Restrict Members
# restrict_chat_member(chat_id, user_id, until_date=None, permissions): Restricts a user's action in a chat(e.g.,sending messages,media).

### Promote Members
# promote_chat_member(chat_id, user_id, can_manage_chat=True, can_delete_messages=True, can_manage_video_chats=False, can_restrict_members=False, can_promote_members=False, can_change_info

### setchat permissions
# set_chat_permissions(chat_id, permissions): Sets default chat permissions for all members of a chat.

#Ban and Unban Users
# ban_chat_member(chat_id, user_id, until_date=None): Bans a member in a chat.
# unban_chat_member(chat_id, user_id): Unbans a previously banned user from a chat.

### Kick Members
# kick_chat_member(chat_id, user_id, until_date=None): Kicks a member in a chat.This is similar to banning but also removes the right to send messages and edit messages in channels. If you do not specify any time, the user will be kicked from all chats they are a member of. Otherwise, the

### Pin and Unpin Messages
# pin_chat_message(chat_id, message_id, disable_notification=False): Pins a message in a group or supergroup chat.
# unpin_chat_message(chat_id, message_id=None): Unpins a current pinned message in a group or supergroup chat.

### Mange Chat Titles and Descriptions
# set_chat_title(chat_id, title): Sets the title of a chat.
# set_chat_description(chat_id, description=None): Sets the description of a group or supergroup chat.

### Set Chat Photo
# set_chat_photo(chat_id, photo): Sets the profile photo for a chat.
# delete_chat_photo(chat_id): Deletes the chat's profile photo.

### Leave a Group
# leave_chat(chat_id): Leaves a group or supergroup chat.

### Delete a Chat
# delete_chat(chat_id, force_delete=True): Deletes a chat. The parameter 'force_delete' determines whether to also delete all messages in the chat.


if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()