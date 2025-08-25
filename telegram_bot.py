import requests
import json
import time
from flask import Flask, request, jsonify
import threading

# Telegram Bot Configuration
TELEGRAM_TOKEN = "8256679491:AAGXq2KaCnMVm5xcOOO3RLoePfiv7BvNd4o"
CHAT_ID = "1026762101"
WEBHOOK_URL = os.environ.get('WEBHOOK_URL', "https://your-domain.com/webhook")

app = Flask(__name__)

class TelegramBot:
    def __init__(self, token):
        self.token = token
        self.base_url = f"https://api.telegram.org/bot{token}"
        
    def send_message(self, chat_id, text, parse_mode="HTML"):
        """Send message to Telegram"""
        url = f"{self.base_url}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": text,
            "parse_mode": parse_mode
        }
        response = requests.post(url, json=payload)
        return response.json()
    
    def send_photo(self, chat_id, photo_path, caption=""):
        """Send photo to Telegram"""
        url = f"{self.base_url}/sendPhoto"
        with open(photo_path, 'rb') as photo:
            files = {'photo': photo}
            data = {
                "chat_id": chat_id,
                "caption": caption
            }
            response = requests.post(url, files=files, data=data)
        return response.json()
    
    def get_updates(self, offset=None):
        """Get updates from Telegram"""
        url = f"{self.base_url}/getUpdates"
        params = {}
        if offset:
            params['offset'] = offset
        response = requests.get(url, params=params)
        return response.json()
    
    def set_webhook(self, url):
        """Set webhook for receiving updates"""
        webhook_url = f"{self.base_url}/setWebhook"
        payload = {"url": url}
        response = requests.post(webhook_url, json=payload)
        return response.json()

# Initialize bot
bot = TelegramBot(TELEGRAM_TOKEN)

def handle_message(message):
    """Handle incoming messages"""
    chat_id = message['chat']['id']
    text = message.get('text', '')
    user_name = message['from'].get('first_name', 'Unknown')
    
    # Command handlers
    if text.startswith('/start'):
        welcome_msg = f"🎉 Merhaba {user_name}! Visa Bot'a hoş geldiniz.\n\n" \
                     f"Kullanılabilir komutlar:\n" \
                     f"/status - Bot durumunu kontrol et\n" \
                     f"/help - Yardım menüsü\n" \
                     f"/info - Bot hakkında bilgi"
        bot.send_message(chat_id, welcome_msg)
    
    elif text.startswith('/status'):
        status_msg = "✅ Bot aktif ve çalışıyor!\n" \
                    f"🕐 Son kontrol: {time.strftime('%H:%M:%S')}"
        bot.send_message(chat_id, status_msg)
    
    elif text.startswith('/help'):
        help_msg = "📋 <b>Visa Bot Komutları:</b>\n\n" \
                  "• /start - Botu başlat\n" \
                  "• /status - Bot durumu\n" \
                  "• /help - Bu yardım menüsü\n" \
                  "• /info - Bot bilgileri\n\n" \
                  "💡 Herhangi bir sorunuz varsa, lütfen bildirin!"
        bot.send_message(chat_id, help_msg)
    
    elif text.startswith('/info'):
        info_msg = "🤖 <b>Visa Bot Bilgileri</b>\n\n" \
                  "• <b>Versiyon:</b> 1.0\n" \
                  "• <b>Durum:</b> Aktif\n" \
                  "• <b>Geliştirici:</b> Visa Bot Team\n" \
                  "• <b>Son Güncelleme:</b> Bugün"
        bot.send_message(chat_id, info_msg)
    
    else:
        # Echo back non-command messages
        echo_msg = f"📝 Mesajınız: {text}\n\nBu bir test mesajıdır."
        bot.send_message(chat_id, echo_msg)

@app.route('/webhook', methods=['POST'])
def webhook():
    """Webhook endpoint for receiving Telegram updates"""
    try:
        data = request.get_json()
        
        if 'message' in data:
            handle_message(data['message'])
        
        return jsonify({'status': 'ok'})
    except Exception as e:
        print(f"Webhook error: {e}")
        return jsonify({'status': 'error'}), 500

@app.route('/send', methods=['POST'])
def send_notification():
    """API endpoint to send notifications"""
    try:
        data = request.get_json()
        message = data.get('message', 'Test notification')
        chat_id = data.get('chat_id', CHAT_ID)
        
        result = bot.send_message(chat_id, message)
        return jsonify({'status': 'success', 'result': result})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

def polling_mode():
    """Run bot in polling mode (alternative to webhook)"""
    offset = None
    print("🤖 Bot polling modunda çalışıyor...")
    
    while True:
        try:
            updates = bot.get_updates(offset)
            
            if updates.get('ok') and updates['result']:
                for update in updates['result']:
                    if 'message' in update:
                        handle_message(update['message'])
                    offset = update['update_id'] + 1
            
            time.sleep(1)  # Wait 1 second between requests
            
        except Exception as e:
            print(f"Polling error: {e}")
            time.sleep(5)

def main():
    """Main function to start the bot"""
    print("🚀 Visa Bot başlatılıyor...")
    
    # Send startup notification
    try:
        bot.send_message(CHAT_ID, "✅ Visa Bot başarıyla başlatıldı!\n🕐 " + time.strftime('%H:%M:%S'))
    except Exception as e:
        print(f"Startup notification error: {e}")
    
    # Check if running on Heroku
    port = int(os.environ.get('PORT', 5000))
    
    # Always use webhook mode on Heroku
    print("🌐 Webhook modu başlatılıyor...")
    app.run(host='0.0.0.0', port=port, debug=False)

if __name__ == "__main__":
    main() 