import telebot
import requests
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

url = 'https://api.thecatapi.com/v1/images/search'
TOKEN = '8687085475:AAG0JFrqmIUFIajQHe4BuhJFk1tNO9RWbFo'
bot = telebot.TeleBot(TOKEN)
keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.add(KeyboardButton('сам такои'))
keyboard.add(KeyboardButton('сам ди'))
keyboard.add(KeyboardButton('да'))
keyboard.add(KeyboardButton('ладно прости выведи кота'))

def get_cat():
    response = requests.get(url).json()
    return response[0]['url']

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, 'ьы казявка', reply_markup=keyboard)

@bot.message_handler(regexp=r'сам такои')
def carton(message):
    bot.send_message(message.chat.id, 'динафиг')

@bot.message_handler(regexp=r'сам ди')
def pipi(message):
    bot.send_message(message.chat.id, 'ты чо абалдел')

@bot.message_handler(regexp=r'да')
def sisi(message):
    bot.send_message(message.chat.id, 'пизда')

@bot.message_handler(regexp=r'ладно прости выведи кота')
def kotek(message):
    bot.send_message(message.chat.id, get_cat())

@bot.message_handler(content_types=['text'])
def send_text(message):
    bot.send_message(message.chat.id, message.text)

bot.infinity_polling()