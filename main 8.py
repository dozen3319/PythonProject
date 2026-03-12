import telebot
import re
from telebot import types

TOKEN = '7958319844:AAH7EMcidbRbf7-bHr3avneizwBqdpv8VlI'
bot = telebot.TeleBot(TOKEN)
def main_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_info = types.KeyboardButton("О проекте! ℹ️")
    markup.add(btn_info)
    return markup

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message,"Привет! Я бот-калькулятор, я могу решить любой пример. Для написания используй символы - '+, -, *, /'", reply_markup=main_keyboard())

@bot.message_handler(func=lambda message: message.text == "О проекте! ℹ️")
def about_project(message):
    about_text = ("Бот калькулятор, выполненный Старчиковым Егором для проекта по программированию. Умеет вычислять простейшие математические примеры.")
    bot.send_message(message.chat.id, about_text, parse_mode="Markdown")

@bot.message_handler(func=lambda message: True)
def calculate(message):
    clean_text = re.sub(r'[^0-9+\-*/()., ]', '', message.text).replace(',', '.')
    if not clean_text.strip():
        bot.reply_to(message, "Пожалуйста, введи корректный математический пример.")
        return
    try:
        result = eval(clean_text, {"__builtins__": None}, {})
        bot.reply_to(message, f"Результат: `{result}`", parse_mode="Markdown")
    except ZeroDivisionError:
        bot.reply_to(message, "На ноль делить нельзя! ❌")
    except Exception:
        bot.reply_to(message, "Не удалось вычислить. Проверь правильность знаков.")

if __name__ == '__main__':
    print("Бот запущен")
    bot.infinity_polling()