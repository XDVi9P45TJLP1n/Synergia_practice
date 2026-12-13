import telebot
from Practice1.bot import get_response

TOKEN = "token"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda m: True)
def handle(message):
    bot.reply_to(message, get_response(message.text))

bot.polling()