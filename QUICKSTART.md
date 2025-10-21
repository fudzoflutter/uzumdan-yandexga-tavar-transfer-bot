# ⚡ Tezkor Boshlash

5 daqiqada botni ishga tushiring!

## 📋 Kerak bo'ladi

- [ ] GitHub akkaunt
- [ ] Render.com akkaunt (bepul)
- [ ] 5 daqiqa vaqt

## 🚀 3 Qadam

### 1️⃣ Telegram Bot Yaratish (1 daqiqa)

Telegram'da **@BotFather** ga o'ting:

```
/newbot
Uzum Yandex Excel Bot
uzum_yandex_excel_bot
```

✅ **Tokenni saqlang!** Masalan: `1234567890:ABC...`

---

### 2️⃣ GitHub'ga Yuklash (2 daqiqa)

```bash
cd excel_merge_bot
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/USERNAME/uzum-yandex-excel-bot.git
git push -u origin main
```

✅ Repository yaratildi!

---

### 3️⃣ Render.com'ga Deploy (2 daqiqa)

1. https://render.com ga kiring
2. **"New +"** → **"Web Service"**
3. GitHub repository'ni ulang
4. Sozlamalar:
   - Name: `uzum-yandex-excel-bot`
   - Runtime: **Python 3**
   - Build: `pip install -r requirements.txt`
   - Start: `python bot.py`
5. **Environment Variable:**
   - Key: `TELEGRAM_BOT_TOKEN`
   - Value: `<sizning_tokeningiz>`
6. **"Create Web Service"**

✅ Deploy boshlandi! 5 minut kuting.

---

## ✅ Test Qiling

Telegram'da:

```
/start
/merge
```

Bot javob bersa - **TAYYOR!** 🎉

---

## 📚 To'liq Qo'llanmalar

- 📖 [README_UZ.md](README_UZ.md) - To'liq dokumentatsiya
- 🚀 [DEPLOY.md](DEPLOY.md) - Batafsil deploy qo'llanmasi  
- 📱 [USAGE.md](USAGE.md) - Foydalanish qo'llanmasi

## ❓ Yordam

Muammo yuz bersa:

1. [DEPLOY.md](DEPLOY.md) - Deploy xatolarini bartaraf etish
2. Render → Logs - Xatolarni ko'rish
3. GitHub Issues - Savol berish

---

**Omad!** 🚀

