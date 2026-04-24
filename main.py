import telebot
import json
import time
import threading
import re
import os
from curl_cffi import requests

TOKEN = ""
bot = telebot.TeleBot(TOKEN)
DATA_FILE = "user_settings.json"


def check_lamoda_price(url, cookies, ua):
    headers = {
        "User-Agent": ua,
        "Cookie": cookies,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
        "Referer": "https://www.lamoda.ru/",
    }
    try:
        response = requests.get(url, headers=headers, impersonate="chrome110")
        if response.status_code != 200:
            return
        prices = re.findall(r'"price":([\d ]+)', response.text)
        if prices:
            return prices[0]
        else:
            return None

    except:
        return None


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

user_steps = {}


@bot.message_handler(commands=['start', 'subscribe'])
def start_subscribe(message):
    msg = bot.send_message(message.chat.id, "Бот предназначен для отслеживание цены товара на Lamoda, Вставь ссылку на товар:")
    bot.register_next_step_handler(msg, process_url)

def process_url(message):
    user_steps[message.chat.id] = {"url": message.text}
    msg = bot.send_message(message.chat.id, "Ок. Теперь вставь свои COOKIE:")
    bot.register_next_step_handler(msg, process_cookies)

def process_cookies(message):
    user_steps[message.chat.id]["cookies"] = message.text
    msg = bot.send_message(message.chat.id, "Теперь вставь свой USER_AGENT:")
    bot.register_next_step_handler(msg, process_ua)

def process_ua(message):
    user_steps[message.chat.id]["ua"] = message.text
    msg = bot.send_message(message.chat.id,"Ниже какой цены присылать уведомление?")
    bot.register_next_step_handler(msg, process_threshold)

def process_threshold(message):
    try:
        cost = int(re.sub(r'\D', '', message.text))
        user_steps[message.chat.id]["threshold"] = cost
        chat_id = (message.chat.id)
        # Сохраняем всё в файл
        all_data = load_data()
        all_data[chat_id] = user_steps[chat_id]
        save_data(all_data)

        bot.send_message(message.chat.id,
                         f"Пришлю уведомление, если она станет {cost} ₽ или ниже.")
    except:
        bot.send_message(message.chat.id, "Ошибка в цене. Попробуй /subscribe заново.")

@bot.message_handler(commands=['unsubscribe'])
def unsubscribe(message):
    all_data = load_data()
    chat_id = str(message.chat.id)
    if chat_id in all_data:
        del all_data[chat_id]
        save_data(all_data)
        bot.send_message(message.chat.id, "Подписка удалена.")
    else:
        bot.send_message(message.chat.id, "У тебя нет активных подписок.")


def monitor_prices():
    while True:
        all_data = load_data()
        for chat_id, settings in all_data.items():
            price = check_lamoda_price(settings['url'], settings['cookies'], settings['ua'])
            if price and int(price) <= int(settings['threshold']):
                msg = f"Текущая цена: {price} ₽\nТвой порог: {settings['threshold']} ₽\n\n{settings['url']}"
                bot.send_message(chat_id, msg)
        #time.sleep(12 * 3600)
        time.sleep(20)


threading.Thread(target=monitor_prices, daemon=True).start()


if __name__ == "__main__":
    bot.infinity_polling(timeout=90, long_polling_timeout=5)