#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import subprocess
import json

def create_heroku_files():
    """Create necessary files for Heroku deployment"""
    
    # Create Procfile
    with open('Procfile', 'w') as f:
        f.write('web: python telegram_bot.py')
    
    # Create runtime.txt
    with open('runtime.txt', 'w') as f:
        f.write('python-3.11.0')
    
    # Create app.json
    app_config = {
        "name": "visa-bot",
        "description": "Telegram Visa Bot",
        "repository": "https://github.com/yourusername/visa-bot",
        "env": {
            "TELEGRAM_TOKEN": {
                "description": "Your Telegram Bot Token",
                "value": "8256679491:AAGXq2KaCnMVm5xcOOO3RLoePfiv7BvNd4o"
            },
            "CHAT_ID": {
                "description": "Your Chat ID",
                "value": "1026762101"
            }
        },
        "buildpacks": [
            {"url": "heroku/python"}
        ]
    }
    
    with open('app.json', 'w') as f:
        json.dump(app_config, f, indent=2)
    
    print("✅ Heroku dosyaları oluşturuldu!")

def deploy_to_heroku():
    """Deploy to Heroku"""
    print("🚀 Heroku'ya deploy ediliyor...")
    
    # Get app name from user
    app_name = input("Heroku uygulama adı girin (örn: visa-bot-2024): ").strip()
    if not app_name:
        app_name = "visa-bot-2024"
    
    commands = [
        f"heroku create {app_name}",
        "git add .",
        "git commit -m 'Initial deployment'",
        "git push heroku main",
        "heroku ps:scale web=1",
        "heroku open"
    ]
    
    for cmd in commands:
        print(f"🔄 Çalıştırılıyor: {cmd}")
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if result.returncode != 0:
                print(f"⚠️  Uyarı: {result.stderr}")
            else:
                print(f"✅ Başarılı: {cmd}")
        except Exception as e:
            print(f"❌ Hata: {e}")
            return False
    
    print("\n🎉 Bot başarıyla deploy edildi!")
    print(f"🌐 Uygulama URL: https://{app_name}.herokuapp.com")
    print("📱 Telegram'da botunuzu test edin!")
    return True

def main():
    print("🌐 Heroku Deployment Aracı")
    print("=" * 30)
    
    print("Bu araç botunuzu Heroku'da sürekli çalışır hale getirir.")
    print("Bilgisayarınızı kapatabilirsiniz!")
    
    choice = input("\nDevam etmek istiyor musunuz? (y/n): ").strip().lower()
    
    if choice == 'y':
        create_heroku_files()
        
        print("\n📋 Gerekli adımlar:")
        print("1. Heroku hesabı oluşturun: https://heroku.com")
        print("2. Heroku CLI yükleyin: https://devcenter.heroku.com/articles/heroku-cli")
        print("3. Terminal'de şu komutları çalıştırın:")
        print("   heroku login")
        print("   python deploy_heroku.py")
        
        deploy_choice = input("\nŞimdi deploy etmek istiyor musunuz? (y/n): ").strip().lower()
        
        if deploy_choice == 'y':
            deploy_to_heroku()
    else:
        print("❌ İptal edildi.")

if __name__ == "__main__":
    main() 