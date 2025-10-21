# 🚀 Render.com ga Deploy Qilish Ko'rsatmalari

Bu qo'llanma sizga Telegram botni Render.com platformasiga bepul deploy qilishda yordam beradi.

## 📋 Boshlashdan Oldin

Sizga kerak bo'ladi:
- ✅ GitHub akkaunt
- ✅ Render.com akkaunt (bepul)
- ✅ Telegram bot tokeni (BotFather'dan)

## 🤖 1-Qadam: Telegram Bot Yaratish

1. **Telegram'da BotFather'ni oching:**
   - Qidiruvda `@BotFather` toping
   - Yoki: https://t.me/BotFather

2. **Yangi bot yarating:**
   ```
   /newbot
   ```

3. **Bot nomini kiriting:**
   ```
   Uzum Yandex Excel Bot
   ```

4. **Bot username'ini kiriting:**
   ```
   uzum_yandex_excel_bot
   ```
   ⚠️ Username `bot` bilan tugashi kerak va noyob bo'lishi kerak

5. **Tokenni saqlang:**
   ```
   1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
   ```
   ⚠️ Bu tokenni hech kimga ko'rsatmang!

6. **Bot sozlamalarini yaxshilang (ixtiyoriy):**
   ```
   /setdescription - Bot tavsifini yozing
   /setabouttext - Bot haqida ma'lumot
   /setuserpic - Bot rasmini yuklang
   ```

## 📦 2-Qadam: GitHub Repository Yaratish

### A) GitHub'da yangi repository yarating

1. GitHub'ga kiring: https://github.com
2. "New repository" tugmasini bosing
3. Repository nomi: `uzum-yandex-excel-bot`
4. Public yoki Private tanlang
5. "Create repository" tugmasini bosing

### B) Kodlarni GitHub'ga yuklang

```bash
# Loyiha papkasiga o'ting
cd excel_merge_bot

# Git'ni ishga tushiring
git init

# Fayllarni qo'shing
git add .

# Commit qiling
git commit -m "Initial commit: Uzum & Yandex Excel Bot"

# GitHub repository'ni ulang
git remote add origin https://github.com/YOUR_USERNAME/uzum-yandex-excel-bot.git

# Push qiling
git branch -M main
git push -u origin main
```

⚠️ `YOUR_USERNAME` o'rniga o'z GitHub username'ingizni yozing!

## 🌐 3-Qadam: Render.com ga Deploy Qilish

### A) Render.com akkaunt yaratish

1. https://render.com ga o'ting
2. "Get Started" tugmasini bosing
3. GitHub akkauntingiz bilan tizimga kiring
4. Render'ga GitHub repository'laringizga ruxsat bering

### B) Yangi Web Service yaratish

1. **Dashboard'ga o'ting:**
   - https://dashboard.render.com

2. **"New +" tugmasini bosing:**
   - "Web Service" tanlang

3. **Repository'ni tanlang:**
   - GitHub repository ro'yxatidan `uzum-yandex-excel-bot` ni toping
   - "Connect" tugmasini bosing

4. **Sozlamalarni to'ldiring:**

   **Basic Settings:**
   - **Name:** `uzum-yandex-excel-bot`
   - **Region:** `Frankfurt (EU Central)` *(Yaqin region)*
   - **Branch:** `main`
   - **Root Directory:** *(bo'sh qoldiring)*

   **Build & Deploy:**
   - **Runtime:** `Python 3`
   - **Build Command:**
     ```bash
     pip install -r requirements.txt
     ```
   - **Start Command:**
     ```bash
     python bot.py
     ```

   **Instance Type:**
   - **Free** *(0$/month)* ✅

5. **Environment Variables qo'shish:**

   - "Advanced" tugmasini bosing
   - "Add Environment Variable" tugmasini bosing
   
   **O'zgaruvchi qo'shing:**
   - **Key:** `TELEGRAM_BOT_TOKEN`
   - **Value:** `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`
   
   ⚠️ Bu yerga o'z bot tokeningizni kiriting!

6. **Deploy qiling:**
   - "Create Web Service" tugmasini bosing
   - ⏳ Render avtomatik deploy boshlaydi (5-10 daqiqa)

## ✅ 4-Qadam: Deploy Natijasini Tekshirish

### Deploy jarayonini kuzatish:

1. **Logs sahifasiga o'ting:**
   - Render Dashboard → Sizning servisingiz → "Logs"

2. **Muvaffaqiyatli deploy:**
   ```
   ==> Starting service...
   ==> Running 'python bot.py'
   INFO - 🤖 Bot ishga tushdi!
   ```

3. **Xatolik bo'lsa:**
   - Loglarni diqqat bilan o'qing
   - TELEGRAM_BOT_TOKEN to'g'ri kiritilganini tekshiring
   - requirements.txt faylidagi kutubxonalarni tekshiring

### Telegram'da test qilish:

1. **Telegram'da botingizni oching:**
   - Qidiruvda bot username'ini yozing
   - Yoki BotFather'dan kelgan linkni bosing

2. **Bot bilan suhbatni boshlang:**
   ```
   /start
   ```

3. **Muvaffaqiyatli javob:**
   - Bot sizga xush kelibsiz xabari yuboradi
   - Tugmalar paydo bo'ladi
   - ✅ Bot ishlayapti!

4. **Bot javob bermasa:**
   - Render Dashboard → Logs'ni tekshiring
   - Service ishlayotganini tekshiring
   - 2-3 daqiqa kuting va qaytadan urinib ko'ring

## 🔄 5-Qadam: Yangilanishlarni Deploy Qilish

Kelajakda kodga o'zgarish kiritsangiz:

```bash
# O'zgarishlarni commit qiling
git add .
git commit -m "Update: yangi funksiya qo'shildi"

# GitHub'ga push qiling
git push origin main
```

⚡ Render avtomatik yangi versiyani deploy qiladi!

## 📊 Render.com Free Plan Cheklovlari

| Parametr | Free Plan | Izoh |
|----------|-----------|------|
| **Narx** | $0/month | Bepul! |
| **RAM** | 512 MB | Telegram bot uchun yetarli |
| **Disk** | Cheklanmagan | Vaqtinchalik fayllar uchun |
| **Bandwidth** | 100 GB/month | Ko'p bot uchun yetarli |
| **Uptime** | Sleep after inactivity | 15 daqiqa faoliyatsizlikdan keyin uxlaydi |
| **Restart** | Birinchi requestda uyg'onadi | 10-30 soniya davom etadi |

⚠️ **Muhim:** Free plan'da bot 15 daqiqa ishlatilmasa, "uxlaydi". Birinchi xabar kelganda avtomatik uyg'onadi (10-30 soniya).

## 🎯 Render.com Afzalliklari

✅ **Free plan bor**
✅ **Auto-deploy (GitHub bilan)**
✅ **HTTPS avtomatik**
✅ **24/7 ishlaydi (aktivlik bo'lganda)**
✅ **Oson sozlash**
✅ **Environment variables xavfsiz**
✅ **Loglarni real-time ko'rish**

## 🛠 Tez-tez So'raladigan Savollar

### 1. Bot 15 daqiqadan keyin uxlaydimi?

Ha, Free plan'da bot ishlatilmasa uxlaydi. Lekin:
- Birinchi xabar kelganda avtomatik uyg'onadi
- Foydalanuvchi atigi 10-30 soniya kutadi
- Ko'p foydalanuvchilar bo'lsa, deyarli hech qachon uxlamaydi

### 2. Qanday qilib botni 24/7 faol saqlash mumkin?

**Variantlar:**

A) **Paid plan** ($7/month):
- Bot hech qachon uxlamaydi
- Tezroq ishlaydi
- Render'da "Starter" plan'ga o'ting

B) **UptimeRobot** (bepul):
- https://uptimerobot.com
- Har 5 daqiqada botingizga ping yuboradi
- Bot uxlamaydi

C) **Cron-job.org** (bepul):
- https://cron-job.org
- Har 5-10 daqiqada HTTP request yuboradi

### 3. Loglarni qanday ko'rish mumkin?

```
Render Dashboard → Sizning servisingiz → Logs
```

Real-time loglarni ko'rasiz.

### 4. Environment variable'ni qanday o'zgartirish mumkin?

```
Render Dashboard → Sizning servisingiz → Environment → Edit
```

O'zgartirganingizdan keyin avtomatik restart bo'ladi.

### 5. Botni qanday to'xtatish mumkin?

```
Render Dashboard → Sizning servisingiz → Settings → Delete Service
```

⚠️ Diqqat: Bu botni butunlay o'chiradi!

### 6. Boshqa platformaga ko'chirish mumkinmi?

Ha! Bot kodi universal. Quyidagi platformalarda ham ishlaydi:
- Heroku
- Railway.app
- Fly.io
- PythonAnywhere
- AWS/GCP/Azure

## 🎨 Qo'shimcha Sozlamalar

### Bot rasmini qo'yish:

1. Telegram'da @BotFather'ga o'ting
2. `/setuserpic` buyrug'ini yuboring
3. Botingizni tanlang
4. Rasm (120x120 yoki kattaroq) yuboring

### Bot tavsifini yozish:

```
/setdescription

Uzum va Yandex platformalari uchun Excel fayllarni 
avtomatik birlashtiruvchi bot. Tovarlar ro'yxati va 
narxlarni bir necha soniyada birlashtiring!
```

### Bot buyruqlarini sozlash:

```
/setcommands

start - Botni boshlash
merge - Fayllarni birlashtirish
help - Yordam
cancel - Bekor qilish
```

## 🔒 Xavfsizlik Maslahatlari

1. **Bot tokenini hech qachon GitHub'ga yuklamang**
   - Faqat Render Environment Variables'da saqlang
   - .gitignore'ga .env qo'shing

2. **Private repository ishlatish yaxshiroq**
   - Bot kodi ochiq bo'lmasligi kerak
   - Render bilan private repo ham ishlaydi

3. **Bot tokenini yangilang (agar tarqaldi):**
   ```
   @BotFather → /token → Botingiz → /revoke
   ```

4. **Loglarni muntazam tekshiring:**
   - Kutilmagan aktivlikni aniqlang
   - Xatolarni tezda bartaraf eting

## 📞 Yordam Kerakmi?

**Render.com Qo'llab-quvvatlash:**
- Docs: https://render.com/docs
- Community: https://community.render.com

**Telegram Bot API:**
- Docs: https://core.telegram.org/bots/api
- python-telegram-bot: https://docs.python-telegram-bot.org

**Ushbu Bot:**
- GitHub Issues: [Sizning repository'ngiz]
- README.md faylini o'qing

---

✅ **Deploy muvaffaqiyatli bo'lsin!** 🚀

Agar bu qo'llanma yordam bergan bo'lsa, GitHub'da ⭐ star bering!

