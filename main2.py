import telebot
import requests
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

url = 'https://api.thecatapi.com/v1/images/search'
TOKEN = '8681373617:AAE6WixM5pHxcZzxG-MZpMAE8gpJB3IA6eM'
bot = telebot.TeleBot(TOKEN)
keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.add(KeyboardButton('котика'))

def get_cat():
    response = requests.get(url).json()
    return response[0]['url']

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, 'привет, я бот который выводит котов, для начала, нажми кнопку "котика" снизу', reply_markup=keyboard)

@bot.message_handler(regexp=r'котика')
def carton(message):
    bot.send_message(message.chat.id, get_cat())

@bot.message_handler(content_types=['text'])
def send_text(message):
    bot.send_message(message.chat.id, message.text)

bot.infinity_polling()