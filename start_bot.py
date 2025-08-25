#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import subprocess

def install_requirements():
    """Install required packages"""
    print("📦 Gerekli paketler yükleniyor...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Paketler başarıyla yüklendi!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Paket yükleme hatası!")
        return False

def check_requirements():
    """Check if required packages are installed"""
    try:
        import requests
        import flask
        return True
    except ImportError:
        return False

def main():
    print("🤖 Visa Bot Başlatıcı")
    print("=" * 30)
    
    # Check if requirements are installed
    if not check_requirements():
        print("📦 Gerekli paketler eksik. Yükleniyor...")
        if not install_requirements():
            print("❌ Paket yükleme başarısız! Lütfen manuel olarak yükleyin:")
            print("pip install -r requirements.txt")
            input("Devam etmek için Enter'a basın...")
            return
    
    print("✅ Tüm paketler hazır!")
    print("\n🔧 Bot modunu seçin:")
    print("1. Polling Modu (Önerilen - Basit)")
    print("2. Webhook Modu (Gelişmiş)")
    print("3. Test Modu (Sadece mesaj gönder)")
    
    choice = input("\nSeçiminiz (1-3): ").strip()
    
    if choice == "1":
        print("\n📡 Polling modu başlatılıyor...")
        print("💡 Bot çalışırken Ctrl+C ile durdurabilirsiniz.")
        os.system("python telegram_bot.py")
    
    elif choice == "2":
        print("\n🌐 Webhook modu başlatılıyor...")
        print("⚠️  Bu mod için dış IP adresiniz gerekli!")
        os.system("python telegram_bot.py")
    
    elif choice == "3":
        print("\n🧪 Test modu başlatılıyor...")
        from bot_test import send_telegram_message
        send_telegram_message("🧪 Test mesajı: Bot başarıyla çalışıyor!")
        print("✅ Test mesajı gönderildi!")
    
    else:
        print("❌ Geçersiz seçim!")

if __name__ == "__main__":
    main() 