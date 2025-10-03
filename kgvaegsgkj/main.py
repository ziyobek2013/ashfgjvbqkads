# weather_bot.py
import telebot
from telebot import types
import requests
import os

# ====== CONFIG: BU YERGA O'Z TOKEN VA API KALITINGIZNI JOYLASHTIRING ======
BOT_TOKEN = "8001304322:AAHxK3ki38ikjRuZ15obr5yNTHmodgDUhkk"
OWM_API_KEY = "PUT_YOUR_OPENWEATHERMAP_API_KEY_HERE"
# =======================================================================

bot = telebot.TeleBot(BOT_TOKEN)

# Foydalanuvchiga ob-havo ma'lumotini olish uchun so'rov yuborish funksiyasi
def get_weather_by_coords(lat, lon, api_key=OWM_API_KEY):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "lat": lat,
        "lon": lon,
        "appid": api_key,
        "units": "metric",
        "lang": "uz"
    }
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    return r.json()

def get_weather_by_city(city_name, api_key=OWM_API_KEY):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city_name,
        "appid": api_key,
        "units": "metric",
        "lang": "uz"
    }
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    return r.json()

def format_weather(data):
    # Data dan kerakli maydonlarni ajratib olamiz
    name = data.get("name", "Joy nomi noma'lum")
    sys = data.get("sys", {})
    country = sys.get("country", "")
    weather = data.get("weather", [{}])[0]
    main = data.get("main", {})
    wind = data.get("wind", {})
    clouds = data.get("clouds", {}).get("all", "—")

    desc = weather.get("description", "").capitalize()
    temp = main.get("temp", "—")
    feels = main.get("feels_like", "—")
    humidity = main.get("humidity", "—")
    pressure = main.get("pressure", "—")
    wind_speed = wind.get("speed", "—")

    text = (
        f"📍 <b>{name}{(', ' + country) if country else ''}</b>\n"
        f"🌤️ <i>{desc}</i>\n\n"
        f"🌡️ Harorat: <b>{temp}°C</b>\n"
        f"🤗 Tana sezgisi: <b>{feels}°C</b>\n"
        f"💧 Namlik: <b>{humidity}%</b>\n"
        f"🔵 Bosim: <b>{pressure} hPa</b>\n"
        f"💨 Shamol: <b>{wind_speed} m/s</b>\n"
        f"☁️ Bulutlik: <b>{clouds}%</b>\n"
    )
    return text

# ====== Komandalar va handlerlar ======
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    kb = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
    loc_button = types.KeyboardButton("📍 Joylashuvni yuborish", request_location=True)
    kb.add(loc_button)
    kb.add("Shahar nomi bilan qidirish")  # foydalanuvchi yozishi uchun hint
    text = (
        "Assalomu alaykum! 👋\n\n"
        "Men ob-havo botiman. Joylashuvingizni yuboring yoki shaharning nomini yozing.\n\n"
        "🔹 Joylashuvni yuborish uchun: 📍 Joylashuvni yuborish tugmasini bosing.\n"
        "🔹 Yoki: shahar nomini (masalan: Tashkent) yozing.\n\n"
        "Yordam uchun /help yozing."
    )
    bot.send_message(message.chat.id, text, reply_markup=kb)

@bot.message_handler(content_types=['location'])
def handle_location(message):
    lat = message.location.latitude
    lon = message.location.longitude
    try:
        data = get_weather_by_coords(lat, lon)
        text = format_weather(data)
        bot.send_message(message.chat.id, text, parse_mode='HTML')
    except requests.HTTPError as e:
        bot.send_message(message.chat.id, "Ob-havo ma'lumotini olishda xatolik yuz berdi. Iltimos, keyinroq qayta urinib ko'ring.")
    except Exception as e:
        bot.send_message(message.chat.id, "Noma'lum xatolik: " + str(e))

@bot.message_handler(func=lambda m: True, content_types=['text'])
def handle_text(message):
    text = message.text.strip()
    # Foydalanuvchidan "Shahar nomi bilan qidirish" tugmasi bosilganda ko'rsatma beramiz
    if text.lower() in ["shahar nomi bilan qidirish", "help", "/help"]:
        bot.send_message(message.chat.id, "Iltimos shahar nomini kiriting (masalan: Tashkent yoki London).")
        return

    # Davomida kiritilgan matnni shahar nomi deb hisoblaymiz
    try:
        data = get_weather_by_city(text)
        reply = format_weather(data)
        bot.send_message(message.chat.id, reply, parse_mode='HTML')
    except requests.HTTPError as e:
        # 404 — shahar topilmadi
        if e.response is not None and e.response.status_code == 404:
            bot.send_message(message.chat.id, "Shahar topilmadi. Iltimos, to'g'ri shahar nomini kiriting.")
        else:
            bot.send_message(message.chat.id, "Ob-havo ma'lumotini olishda xatolik yuz berdi. Iltimos, keyinroq urinib ko'ring.")
    except Exception as e:
        bot.send_message(message.chat.id, "Noma'lum xatolik: " + str(e))

# Oddiy ping komandasi
@bot.message_handler(commands=['ping'])
def ping(message):
    bot.send_message(message.chat.id, "Pong 🟢")

# Botni doimiy tinglash
if __name__ == "__main__":
    print("Bot ishga tushdi...")
    bot.infinity_polling(timeout=60, long_polling_timeout=60)
