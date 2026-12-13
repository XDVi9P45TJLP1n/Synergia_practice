import telebot
from bot_core import SynergyAIAssistant
import os

TOKEN = 'ВАШ_ТОКЕН_ОТ_BOTFATHER'
bot = telebot.TeleBot(TOKEN)

# Инициализируем ИИ-ядро
ai_assistant = SynergyAIAssistant()

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я ИИ-ассистент Университета «Синергия». Задай мне любой вопрос про учебу, оплату или личный кабинет.")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    # Отправляем статус "печатает..."
    bot.send_chat_action(message.chat.id, 'typing')
    
    # Получаем ответ от ИИ
    response = ai_assistant.get_response(message.text)
    
    bot.reply_to(message, response)

if __name__ == '__main__':
    print("Бот запущен в Telegram...")
    bot.polling(none_stop=True)