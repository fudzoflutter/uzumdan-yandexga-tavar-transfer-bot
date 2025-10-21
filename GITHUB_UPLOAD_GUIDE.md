# 📤 GitHub'ga Yuklash Qo'llanmasi

## ✅ YUKLASH KERAK BO'LGAN FAYLLAR

Quyidagi BARCHA fayllarni GitHub'ga yuklang:

```
excel_merge_bot/
├── bot.py                    ✅ YUK
├── excel_processor.py        ✅ YUK
├── test_processor.py         ✅ YUK
├── requirements.txt          ✅ YUK
├── start.sh                  ✅ YUK
├── env.example               ✅ YUK
├── .gitignore               ✅ YUK
├── LICENSE                   ✅ YUK
├── README.md                 ✅ YUK
├── README_UZ.md              ✅ YUK
├── DEPLOY.md                 ✅ YUK
├── USAGE.md                  ✅ YUK
├── QUICKSTART.md             ✅ YUK
└── PROJECT_SUMMARY.md        ✅ YUK
```

## ❌ YUKLASH KERAK EMAS

Quyidagi fayllarni GitHub'ga **YUKLASH KERAK EMAS**:

```
❌ .env                    (bot token bu yerda - MAXFIY!)
❌ *.xlsx                  (Excel fayllar)
❌ venv/                   (Virtual environment)
❌ __pycache__/            (Python cache)
❌ *.pyc                   (Compiled Python)
❌ .DS_Store               (Mac OS fayli)
```

⚠️ **MUHIM:** `.gitignore` fayli bu fayllarni avtomatik ignore qiladi!

## 🔐 BOT TOKEN QAYERDA?

### ❌ GitHub'da EMAS!

Bot tokenni **hech qachon** GitHub'ga yuklamang:
- ❌ bot.py ichida emas
- ❌ .env faylida emas
- ❌ Hech qanday faylda emas

### ✅ Render.com'da!

Bot token **faqat** Render.com'da Environment Variables'da:

```
Render Dashboard
  → Sizning servisingiz
    → Environment
      → Add Environment Variable
        → Key: TELEGRAM_BOT_TOKEN
        → Value: 1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
```

## 📋 Qadamlar

### 1️⃣ GitHub'ga Yuklash

```bash
cd excel_merge_bot

# Git'ni boshlash
git init

# Barcha fayllarni qo'shish (.gitignore avtomatik filter qiladi)
git add .

# Tekshirish - qanday fayllar qo'shilganini ko'rish
git status

# Commit qilish
git commit -m "Initial commit: Uzum & Yandex Excel Bot"

# GitHub repository yaratish (GitHub websiteda)
# Keyin ulash:
git remote add origin https://github.com/USERNAME/uzum-yandex-excel-bot.git

# Yuklash
git branch -M main
git push -u origin main
```

### 2️⃣ Bot Tokenni Render.com'ga Qo'yish

1. **Render.com** ga kiring
2. **Web Service** yarating
3. **Environment** bo'limiga o'ting
4. **"Add Environment Variable"** bosing
5. Qo'shing:
   - **Key:** `TELEGRAM_BOT_TOKEN`
   - **Value:** `<BotFather'dan olgan tokeningiz>`
6. **Save** bosing

### 3️⃣ Tekshirish

GitHub'da fayllarni tekshiring:
- ✅ .env fayli YO'Q
- ✅ venv/ papkasi YO'Q
- ✅ *.xlsx fayllar YO'Q
- ✅ Faqat kod va dokumentatsiya fayllar bor

## 🔒 Xavfsizlik

### Bot Token Qoidalari:

1. **Hech qachon GitHub'ga yuklamang**
   - Public repository bo'lsa - hamma ko'radi
   - Private bo'lsa ham - tavsiya qilinmaydi

2. **Faqat Environment Variables'da saqlang**
   - Render.com
   - Heroku
   - Boshqa hosting

3. **Agar tokenni tasodifan GitHub'ga yuklab qo'ysangiz:**
   ```
   @BotFather → /token → Botingiz → /revoke
   ```
   Yangi token oling va Render'da yangilang!

## 💡 Lokal Testlash Uchun

Agar kompyuteringizda test qilmoqchi bo'lsangiz:

1. `.env` faylini yarating (GitHub'ga yuklanmaydi):
   ```bash
   echo "TELEGRAM_BOT_TOKEN=your_token_here" > .env
   ```

2. Botni ishga tushiring:
   ```bash
   export TELEGRAM_BOT_TOKEN="your_token"
   python bot.py
   ```

⚠️ Lekin `.env` faylini GitHub'ga **YUKMANG**!

## ✅ To'g'ri Yo'l

```
┌─────────────────────────────────────────────┐
│                                             │
│  Kod fayllar      →  GitHub  ✅             │
│  Dokumentatsiya   →  GitHub  ✅             │
│  Bot Token        →  Render  ✅             │
│                                             │
│  .env             →  GitHub  ❌ (YUKLAMANG) │
│  Excel fayllar    →  GitHub  ❌ (YUKLAMANG) │
│                                             │
└─────────────────────────────────────────────┘
```

## 🎯 Xulosa

1. **Barcha kod va dokumentatsiya fayllarni GitHub'ga yuklang**
2. **Bot tokenni faqat Render.com Environment Variables'da saqlang**
3. **.gitignore fayli avtomatik maxfiy fayllarni filter qiladi**
4. **Hech qachon bot tokenni kod ichiga yozmang!**

---

✅ **Xavfsiz va to'g'ri!** 🔐
