#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import subprocess
import webbrowser

def create_github_repo():
    """Create GitHub repository"""
    print("🌐 GitHub Repository Oluşturma")
    print("=" * 30)
    
    repo_name = input("GitHub repository adı girin (örn: visa-bot): ").strip()
    if not repo_name:
        repo_name = "visa-bot"
    
    print(f"\n📋 GitHub'da repository oluşturun:")
    print(f"1. https://github.com/new adresine gidin")
    print(f"2. Repository adı: {repo_name}")
    print(f"3. Public seçin")
    print(f"4. 'Create repository' tıklayın")
    
    input("\nRepository oluşturduktan sonra Enter'a basın...")
    
    return repo_name

def setup_git_and_push():
    """Setup Git and push to GitHub"""
    print("\n🔄 Git ayarları yapılıyor...")
    
    # Git commands
    commands = [
        'git init',
        'git add .',
        'git commit -m "Initial commit - Visa Bot"',
        'git branch -M main'
    ]
    
    for cmd in commands:
        print(f"Çalıştırılıyor: {cmd}")
        try:
            subprocess.run(cmd, shell=True, check=True)
            print(f"✅ Başarılı: {cmd}")
        except subprocess.CalledProcessError as e:
            print(f"❌ Hata: {e}")
            return False
    
    return True

def push_to_github(repo_name, username):
    """Push to GitHub"""
    print(f"\n📤 GitHub'a push ediliyor...")
    
    remote_url = f"https://github.com/{username}/{repo_name}.git"
    
    commands = [
        f'git remote add origin {remote_url}',
        'git push -u origin main'
    ]
    
    for cmd in commands:
        print(f"Çalıştırılıyor: {cmd}")
        try:
            subprocess.run(cmd, shell=True, check=True)
            print(f"✅ Başarılı: {cmd}")
        except subprocess.CalledProcessError as e:
            print(f"❌ Hata: {e}")
            return False
    
    return True

def deploy_to_heroku(repo_name):
    """Deploy to Heroku using GitHub integration"""
    print(f"\n🚀 Heroku'ya deploy ediliyor...")
    
    # Open Heroku dashboard
    webbrowser.open(f"https://dashboard.heroku.com/new")
    
    print(f"\n📋 Heroku'da yapılacaklar:")
    print(f"1. 'Create new app' tıklayın")
    print(f"2. App name: {repo_name}-bot")
    print(f"3. Region: United States")
    print(f"4. 'Create app' tıklayın")
    print(f"5. 'Deploy' sekmesine gidin")
    print(f"6. 'GitHub' seçin ve bağlayın")
    print(f"7. Repository: {repo_name} seçin")
    print(f"8. 'Deploy Branch' tıklayın")
    
    input("\nDeploy tamamlandıktan sonra Enter'a basın...")
    
    return True

def main():
    print("🚀 GitHub + Heroku Deployment Aracı")
    print("=" * 40)
    
    # Get GitHub username
    username = input("GitHub kullanıcı adınızı girin: ").strip()
    if not username:
        print("❌ GitHub kullanıcı adı gerekli!")
        return
    
    # Create GitHub repo
    repo_name = create_github_repo()
    
    # Setup Git
    if not setup_git_and_push():
        print("❌ Git setup hatası!")
        return
    
    # Push to GitHub
    if not push_to_github(repo_name, username):
        print("❌ GitHub push hatası!")
        return
    
    # Deploy to Heroku
    if not deploy_to_heroku(repo_name):
        print("❌ Heroku deploy hatası!")
        return
    
    print(f"\n🎉 Başarılı! Bot deploy edildi!")
    print(f"🌐 GitHub: https://github.com/{username}/{repo_name}")
    print(f"🚀 Heroku: https://{repo_name}-bot.herokuapp.com")
    print(f"📱 Telegram'da botunuzu test edin!")

if __name__ == "__main__":
    main() 