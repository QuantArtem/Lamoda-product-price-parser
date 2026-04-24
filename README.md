# Lamoda Price Monitor Bot

Telegram bot designed to automatically track prices for items on Lamoda. The bot monitors price changes in the background and sends notification when the price drops below your specified threshold.

---

##  Key Features

* **Anti-Bot Bypass:** Implements `curl_cffi` to mimic real browser behavior.
* **Multithreaded Engine:** Features a background monitoring system running on a separate threa.
* **Data Persistence:** Automatically saves user settings, URLs, and cookies to a JSON database, allowing the bot to recover state after a restart.
* **Robust Connectivity:** Built with `infinity_polling` to handle network fluctuations and maintain a stable connection to the Telegram API.

## Tech Stack

* **Language:** Python 3.13
* **Framework:** `pyTelegramBotAPI` (Telebot)
* **Request Engine:** `curl_cffi` (impersonate mode)
* **Concurrency:** `threading`
* **Data Format:** JSON

---

## Installation & Setup

1.  **Clone the repository:**

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configure the Bot:**
    * Open `bot.py` and replace `YOUR_TELEGRAM_TOKEN` with your actual bot token from @BotFather.
  

4.  **Run the application:**
    ```bash
    python bot.py
    ```

---

##  Usage

1.  Send `/subscribe` to the bot.
2.  Provide the Lamoda product URL.
3.  Paste your session cookies.
4.  Set your target price threshold.
5.  Wait for the price drop notification!