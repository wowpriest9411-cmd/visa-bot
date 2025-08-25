@echo off
title GitHub Push
echo 🚀 GitHub'a Push Ediliyor...
echo.

echo 📋 Git komutları çalıştırılıyor...
echo.

"C:\Program Files\Git\bin\git.exe" remote add origin https://github.com/wowpriest9411-cmd/visa-bot.git 2>nul
if %errorlevel% neq 0 (
    echo ℹ️ Remote zaten mevcut, devam ediliyor...
)

"C:\Program Files\Git\bin\git.exe" branch -M main
if %errorlevel% neq 0 (
    echo ❌ Branch rename hatası!
    pause
    exit /b 1
)

echo 🔄 GitHub'a push ediliyor...
"C:\Program Files\Git\bin\git.exe" push -u origin main
if %errorlevel% neq 0 (
    echo ❌ Push hatası!
    pause
    exit /b 1
)

echo.
echo ✅ Başarılı! Kod GitHub'a push edildi!
echo 🌐 https://github.com/wowpriest9411-cmd/visa-bot
echo.
echo 🚀 Şimdi Heroku'ya deploy edebilirsiniz!
echo.
pause 