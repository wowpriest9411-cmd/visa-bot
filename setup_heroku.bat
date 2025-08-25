@echo off
title Heroku Kurulum Aracı
echo 🚀 Heroku Kurulum Aracı
echo ========================
echo.

echo 📋 Gerekli adımlar:
echo 1. Git yükleme
echo 2. Heroku CLI yükleme
echo 3. Heroku hesabı oluşturma
echo 4. Bot deployment
echo.

echo ⚠️  Bu işlem internet bağlantısı gerektirir!
echo.

set /p choice="Devam etmek istiyor musunuz? (y/n): "

if /i "%choice%"=="y" (
    echo.
    echo 📥 Git yükleniyor...
    start https://git-scm.com/download/win
    
    echo.
    echo 📥 Heroku CLI yükleniyor...
    start https://devcenter.heroku.com/articles/heroku-cli
    
    echo.
    echo 🌐 Heroku hesabı oluşturun:
    start https://signup.heroku.com/
    
    echo.
    echo ✅ Kurulum tamamlandıktan sonra:
    echo 1. Terminal'i yeniden başlatın
    echo 2. heroku login komutunu çalıştırın
    echo 3. python deploy_heroku.py komutunu çalıştırın
    echo.
    pause
) else (
    echo ❌ İptal edildi.
    pause
) 