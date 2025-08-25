import requests

TELEGRAM_TOKEN = "8256679491:AAGXq2KaCnMVm5xcOOO3RLoePfiv7BvNd4o"
CHAT_ID = "1026762101"

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text}
    requests.post(url, data=payload)

# Test mesajı
send_telegram_message("✅ Bot çalışıyor! Artık Telegram'dan bildirim alıyorsun.")
