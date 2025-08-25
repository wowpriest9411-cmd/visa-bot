# 🤖 Visa Bot - Telegram Entegrasyonu

Bu proje, Telegram bot entegrasyonu ile visa takip sistemi için geliştirilmiştir.

## 📋 Özellikler

- ✅ Telegram mesaj gönderme
- ✅ Komut tabanlı bot yanıtları
- ✅ Polling ve Webhook modları
- ✅ Flask web sunucusu desteği
- ✅ Otomatik paket yükleme

## 🚀 Hızlı Başlangıç

### 1. Basit Kullanım
```bash
python start_bot.py
```

### 2. Manuel Kurulum
```bash
pip install -r requirements.txt
python telegram_bot.py
```

## 📁 Dosya Yapısı

- `telegram_bot.py` - Ana bot dosyası
- `start_bot.py` - Kolay başlatıcı
- `bot_test.py` - Test dosyası
- `requirements.txt` - Gerekli paketler

## 🔧 Bot Komutları

| Komut | Açıklama |
|-------|----------|
| `/start` | Botu başlat |
| `/status` | Bot durumunu kontrol et |
| `/help` | Yardım menüsü |
| `/info` | Bot bilgileri |

## 🌐 Webhook Kurulumu

Webhook modu için:

1. Dış IP adresinizi alın
2. Port forwarding yapın (5000)
3. SSL sertifikası ekleyin (önerilen)
4. `telegram_bot.py` dosyasında `WEBHOOK_URL`'yi güncelleyin

## 📱 Telegram Bot Kurulumu

1. @BotFather ile bot oluşturun
2. Token'ı alın
3. `TELEGRAM_TOKEN` değişkenini güncelleyin
4. Chat ID'nizi alın ve `CHAT_ID`'yi güncelleyin

## 🛠️ Geliştirme

### Yeni Komut Ekleme
```python
elif text.startswith('/yeni_komut'):
    response = "Yeni komut yanıtı"
    bot.send_message(chat_id, response)
```

### Mesaj Gönderme
```python
from telegram_bot import bot
bot.send_message(CHAT_ID, "Merhaba!")
```

## ⚠️ Güvenlik

- Token'ları güvenli tutun
- Webhook URL'lerini HTTPS kullanın
- Rate limiting uygulayın

## 📞 Destek

Herhangi bir sorun yaşarsanız:
1. Logları kontrol edin
2. Token'ları doğrulayın
3. İnternet bağlantınızı kontrol edin

## 🔄 Güncellemeler

- v1.0: Temel bot özellikleri
- v1.1: Webhook desteği eklendi
- v1.2: Komut sistemi geliştirildi 