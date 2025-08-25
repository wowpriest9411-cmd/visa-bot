@echo off
title Complete GitHub Setup
echo 🚀 Tam GitHub Kurulumu
echo =====================
echo.

echo 📋 Git ayarları yapılıyor...
"C:\Program Files\Git\bin\git.exe" config --global user.email "visabot@example.com"
"C:\Program Files\Git\bin\git.exe" config --global user.name "Visa Bot"

echo.
echo 📁 Dosyalar ekleniyor...
"C:\Program Files\Git\bin\git.exe" add .

echo.
echo 💾 Commit yapılıyor...
"C:\Program Files\Git\bin\git.exe" commit -m "Initial commit - Visa Bot"

echo.
echo 🔄 Branch main olarak değiştiriliyor...
"C:\Program Files\Git\bin\git.exe" branch -M main

echo.
echo 🔗 Remote ekleniyor...
"C:\Program Files\Git\bin\git.exe" remote add origin https://github.com/wowpriest9411-cmd/visa-bot.git 2>nul
if %errorlevel% neq 0 (
    echo ℹ️ Remote zaten mevcut
)

echo.
echo 📤 GitHub'a push ediliyor...
"C:\Program Files\Git\bin\git.exe" push -u origin main

if %errorlevel% equ 0 (
    echo.
    echo ✅ Başarılı! Kod GitHub'a push edildi!
    echo 🌐 https://github.com/wowpriest9411-cmd/visa-bot
    echo.
    echo 🚀 Şimdi Heroku'ya deploy edebilirsiniz!
    echo.
    echo 📋 Heroku'da yapılacaklar:
    echo 1. https://dashboard.heroku.com/new adresine gidin
    echo 2. App name: visa-bot-2024
    echo 3. Deploy sekmesine gidin
    echo 4. GitHub'ı seçin ve bağlayın
    echo 5. visa-bot repository'sini seçin
    echo 6. Deploy Branch tıklayın
    echo.
) else (
    echo.
    echo ❌ Push hatası! Lütfen GitHub credentials'larınızı kontrol edin.
    echo.
)

pause 