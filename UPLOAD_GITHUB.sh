#!/bin/bash

echo "🚀 GitHub'ga yuklash boshlandi..."
echo ""

# 1. Git init
echo "1️⃣ Git'ni ishga tushirish..."
git init
git branch -M main

# 2. Git config (agar kerak bo'lsa)
echo "2️⃣ Git sozlamalari..."
# git config user.name "Your Name"
# git config user.email "your-email@example.com"

# 3. Add files
echo "3️⃣ Fayllarni qo'shish..."
git add .

# 4. Show status
echo "4️⃣ Qo'shilgan fayllar:"
git status --short

# 5. Commit
echo ""
echo "5️⃣ Commit qilish..."
git commit -m "Initial commit: Uzum & Yandex Excel Bot v1.0"

echo ""
echo "✅ Tayyor!"
echo ""
echo "📋 Keyingi qadamlar:"
echo "1. GitHub'da PRIVATE repository yarating: uzum-yandex-excel-bot"
echo "2. Quyidagi buyruqlarni bajaring:"
echo ""
echo "   git remote add origin https://github.com/USERNAME/uzum-yandex-excel-bot.git"
echo "   git push -u origin main"
echo ""
echo "⚠️ USERNAME o'rniga o'z GitHub username'ingizni yozing!"
