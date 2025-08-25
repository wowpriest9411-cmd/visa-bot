#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import win32serviceutil
import win32service
import win32event
import servicemanager
import socket
import sys
import os
import time
import threading

class VisaBotService(win32serviceutil.ServiceFramework):
    _svc_name_ = "VisaBotService"
    _svc_display_name_ = "Visa Bot Telegram Service"
    _svc_description_ = "Telegram Visa Bot için Windows Servisi"

    def __init__(self, args):
        win32serviceutil.ServiceFramework.__init__(self, args)
        self.stop_event = win32event.CreateEvent(None, 0, 0, None)
        self.running = False

    def SvcStop(self):
        """Servisi durdur"""
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        win32event.SetEvent(self.stop_event)
        self.running = False

    def SvcDoRun(self):
        """Servisi çalıştır"""
        self.running = True
        self.main()

    def main(self):
        """Ana bot fonksiyonu"""
        try:
            # Bot dizinine geç
            os.chdir(r"C:\Users\baske\OneDrive\Masaüstü\visabot")
            
            # Bot modülünü import et
            from telegram_bot import bot, polling_mode
            
            # Başlangıç mesajı gönder
            bot.send_message("1026762101", "🔄 Bot Windows servisi olarak başlatıldı!")
            
            # Polling modunda çalıştır
            polling_mode()
            
        except Exception as e:
            # Hata durumunda log tut
            with open("bot_error.log", "a") as f:
                f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - Hata: {e}\n")

def install_service():
    """Servisi yükle"""
    try:
        win32serviceutil.InstallService(
            VisaBotService._svc_name_,
            VisaBotService._svc_display_name_,
            VisaBotService._svc_description_
        )
        print("✅ Servis başarıyla yüklendi!")
        print("📋 Servisi başlatmak için:")
        print("   net start VisaBotService")
        print("📋 Servisi durdurmak için:")
        print("   net stop VisaBotService")
        return True
    except Exception as e:
        print(f"❌ Servis yükleme hatası: {e}")
        return False

def uninstall_service():
    """Servisi kaldır"""
    try:
        win32serviceutil.RemoveService(VisaBotService._svc_name_)
        print("✅ Servis başarıyla kaldırıldı!")
        return True
    except Exception as e:
        print(f"❌ Servis kaldırma hatası: {e}")
        return False

def main():
    print("🖥️ Windows Servisi Kurulum Aracı")
    print("=" * 35)
    print("Bu araç botunuzu Windows servisi olarak çalıştırır.")
    print("Bilgisayar açıldığında otomatik başlar!")
    
    print("\n📋 Seçenekler:")
    print("1. Servisi yükle")
    print("2. Servisi kaldır")
    print("3. Servisi başlat")
    print("4. Servisi durdur")
    print("5. Çıkış")
    
    choice = input("\nSeçiminiz (1-5): ").strip()
    
    if choice == "1":
        install_service()
    elif choice == "2":
        uninstall_service()
    elif choice == "3":
        os.system("net start VisaBotService")
    elif choice == "4":
        os.system("net stop VisaBotService")
    elif choice == "5":
        print("👋 Çıkılıyor...")
    else:
        print("❌ Geçersiz seçim!")

if __name__ == '__main__':
    if len(sys.argv) == 1:
        main()
    else:
        win32serviceutil.HandleCommandLine(VisaBotService) 