# sender.py
import requests, time

class TelegramSender:
    def __init__(self, bot_token, chat_id):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.base = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"

    def send(self, text):
        # use markdown formatting
        payload = {"chat_id": self.chat_id, "text": text, "parse_mode": "Markdown"}
        try:
            r = requests.post(self.base, data=payload, timeout=10)
            return r.status_code == 200
        except Exception as e:
            print("Telegram send error:", e)
            return False
