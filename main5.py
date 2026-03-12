import telebot
import requests

# Твой токен от @BotFather
BOT_TOKEN = "ВАШ_ТГ_ТОКЕН"

bot = telebot.TeleBot(BOT_TOKEN)

def get_main_keyboard():
    keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    location_button = telebot.types.KeyboardButton(text="📍 Найти интересное рядом", request_location=True)
    keyboard.add(location_button)
    return keyboard

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет! Отправь мне свою локацию, и я найду погоду и интересные места поблизости через открытые источники.",
        reply_markup=get_main_keyboard()
    )

@bot.message_handler(content_types=['location'])
def handle_location(message):
    lat = message.location.latitude
    lon = message.location.longitude
    bot.send_message(message.chat.id, "🔍 Опрашиваю спутники...")

    try:
        weather_url = f"https://api.open-meteo.com{lat}&longitude={lon}&current_weather=true"
        weather_res = requests.get(weather_url).json()
        temp = weather_res['current_weather']['temperature']

        overpass_url = "https://overpass-api.de/api/interpreter"
        overpass_query = f"""
        [out:json];
        nwr(around:1500, {lat}, {lon})[tourism];
        out center 5;
        """
        response = requests.get(overpass_url, params={'data': overpass_query}, timeout=10)
        places_data = response.json()

        places_list = []
        for element in places_data.get('elements', []):
            name = element.get('tags', {}).get('name')
            if name:
                places_list.append(f"🏛 {name}")

        places_text = "\n".join(places_list) if places_list else "Достопримечательностей в пешей доступности не найдено."

        msg = (
            f"🌡 *Погода:* {temp}°C\n\n"
            f"📍 *Места рядом (1.5 км):*\n{places_text}"
        )
        bot.send_message(message.chat.id, msg, parse_mode="Markdown")

    except Exception as e:
        bot.send_message(message.chat.id, "❌ Не удалось получить данные. Попробуй еще раз чуть позже.")
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    print("Бот запущен и готов к работе!")
    bot.infinity_polling()