import telebot
import requests
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

BOT_TOKEN = ""

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id,
    'Привет! Я бот-калькулятор, для начала нажми кнопку ниже☁️',
    )