# 🤖 Uzum & Yandex Excel Birlashtirish Boti

Professional Telegram bot for merging Uzum marketplace files with Yandex template.

## 📋 Tavsif

Bu bot Uzum platformasidagi tovarlar ro'yxati va narxlar fayllarini Yandex Marketplace shabloni bilan birlashtiradi va tayyor Excel fayl yaratadi.

## ✨ Imkoniyatlar

- 📤 3 ta Excel faylni qabul qiladi
- 🔄 SKU bo'yicha avtomatik birlashtirish
- ✅ To'liq xatoliklarni qayta ishlash
- 🎨 Chiroyli va tushunarli interfeys
- 📊 Tayyor Excel fayl yaratish
- 🚀 Render.com ga deploy qilish uchun tayyor

## 📥 Kerakli Fayllar

Bot 3 ta faylni ketma-ket so'raydi:

1. **Ombordagi tovarlar ro'yxati** (`stock.xlsx`)
   - Varaq: "Список товаров"
   - Ma'lumotlar: SKU_ID, mahsulot nomi, shtrixkod

2. **Tovarlar narxlari** (`products-prices.xlsx`)
   - Varaq: "Sheet0"
   - Ma'lumotlar: SKU_id, narxlar, chegirmalar

3. **Yandex shabloni** (`yandex.xlsx`)
   - Varaq: "Mahsulotlar ro'yxati"
   - Vazifasi: Natija strukturasi

## 🚀 O'rnatish va Ishga Tushirish

### Lokal kompyuterda test qilish

1. **Repository'ni klonlash:**
```bash
git clone <repository-url>
cd excel_merge_bot
```

2. **Virtual environment yaratish:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate  # Windows
```

3. **Kutubxonalarni o'rnatish:**
```bash
pip install -r requirements.txt
```

4. **Bot tokenni sozlash:**

BotFather'dan bot yarating va tokenni oling:
- Telegram'da @BotFather ga boring
- `/newbot` buyrug'ini yuboring
- Bot nomini va username'ini kiriting
- Tokenni nusxalang

5. **Environment o'zgaruvchisini sozlash:**
```bash
# Linux/Mac
export TELEGRAM_BOT_TOKEN="your_token_here"

# Windows
set TELEGRAM_BOT_TOKEN=your_token_here
```

6. **Botni ishga tushirish:**
```bash
python bot.py
```

## 🌐 Render.com ga Deploy Qilish

### 1-qadam: GitHub'ga yuklash

```bash
# Git repository yarating
git init
git add .
git commit -m "Initial commit"

# GitHub'ga push qiling
git remote add origin <your-github-repo-url>
git push -u origin main
```

### 2-qadam: Render.com da sozlash

1. **Render.com ga kiring:**
   - https://render.com ga o'ting
   - GitHub akkauntingiz bilan tizimga kiring

2. **Yangi Web Service yarating:**
   - Dashboard → "New +"
   - "Web Service" tanlang
   - GitHub repository'ngizni ulang

3. **Sozlamalar:**
   - **Name:** `uzum-yandex-excel-bot` (yoki o'zingizga mos nom)
   - **Region:** `Frankfurt (EU Central)` (yoki yaqin region)
   - **Branch:** `main`
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python bot.py`
   - **Instance Type:** `Free` (boshlanish uchun)

4. **Environment Variables qo'shish:**
   - "Environment" bo'limiga o'ting
   - "Add Environment Variable" tugmasini bosing
   - **Key:** `TELEGRAM_BOT_TOKEN`
   - **Value:** Sizning bot tokeningiz

5. **Deploy qilish:**
   - "Create Web Service" tugmasini bosing
   - Render avtomatik deploy qiladi (5-10 daqiqa)

### 3-qadam: Tekshirish

1. Telegram'da botingizni toping
2. `/start` buyrug'ini yuboring
3. Bot javob bersa - muvaffaqiyatli! 🎉

## 📱 Botdan Foydalanish

1. **Botni boshlash:**
   ```
   /start
   ```

2. **Yangi birlashtirish:**
   ```
   /merge
   ```

3. **Fayllarni yuborish:**
   - Bot 3 ta faylni ketma-ket so'raydi
   - Har bir fayldan keyin tasdiqlash xabari keladi

4. **Natijani olish:**
   - Bot avtomatik birlashtiradi
   - Tayyor Excel faylni yuboradi
   - Statistika ko'rsatiladi

5. **Bekor qilish:**
   ```
   /cancel
   ```

6. **Yordam:**
   ```
   /help
   ```

## 🎯 Natija

Bot quyidagi ustunlarni to'ldiradi:

✅ **To'ldiriladi:**
- Sizning SKU
- Mahsulot nomi
- Shtrixkod
- Narxi
- Chizilgan narx
- Valyuta (UZS)

📝 **Qo'lda to'ldirish kerak:**
- Rasmga havola
- Mahsulot tavsifi
- Bozordagi kategoriya
- Brend

## 🛠 Texnologiyalar

- **Python 3.11+**
- **python-telegram-bot 20.7** - Telegram Bot API
- **pandas 2.1.4** - Excel ma'lumotlarini qayta ishlash
- **openpyxl 3.1.2** - Excel fayllar bilan ishlash

## 📁 Fayl Strukturasi

```
excel_merge_bot/
│
├── bot.py                 # Asosiy bot fayli
├── excel_processor.py     # Excel birlashtirish logikasi
├── requirements.txt       # Python kutubxonalari
├── env.example           # Environment o'zgaruvchilar namunasi
├── start.sh              # Ishga tushirish skripti
└── README.md             # Dokumentatsiya
```

## 🔧 Sozlamalar

### Environment Variables

| O'zgaruvchi | Tavsif | Majburiy |
|------------|--------|----------|
| `TELEGRAM_BOT_TOKEN` | Telegram bot token (BotFather'dan) | Ha ✅ |

## 📊 Ishlash Printsipi

```
1. Foydalanuvchi 3 ta fayl yuboradi
   ↓
2. Bot fayllarni vaqtinchalik saqlaydi
   ↓
3. Excel fayllar o'qiladi va tekshiriladi
   ↓
4. stock.xlsx va products-prices.xlsx SKU bo'yicha birlashtiriladi
   ↓
5. Ma'lumotlar Yandex shabloniga joylashtiriladi
   ↓
6. Tayyor Excel fayl yaratiladi
   ↓
7. Foydalanuvchiga fayl yuboriladi
   ↓
8. Vaqtinchalik fayllar o'chiriladi
```

## ❗ Xatolarni Bartaraf Etish

### Bot javob bermayapti
- Render.com da botning ishlayotganini tekshiring
- Loglarni ko'ring: Render Dashboard → Logs
- TELEGRAM_BOT_TOKEN to'g'ri kiritilganini tekshiring

### "Faylni o'qishda xatolik"
- Fayllar .xlsx formatida ekanligini tekshiring
- Kerakli varaqlar mavjudligini tekshiring
- Fayl buzilmagan ekanligini tekshiring

### "SKU bo'yicha mos ma'lumot topilmadi"
- stock.xlsx va products-prices.xlsx da bir xil SKU'lar borligini tekshiring
- SKU ustunlari to'g'ri nomlanganini tekshiring

### Render.com da deploy xatosi
- Build loglarni ko'ring
- requirements.txt da barcha kutubxonalar borligini tekshiring
- Python versiyasini tekshiring (3.11+)

## 📞 Qo'llab-quvvatlash

Savollar yoki muammolar bo'lsa:
- GitHub Issues: [Issues sahifasi]
- Email: your-email@example.com
- Telegram: @yourusername

## 📄 Litsenziya

MIT License - batafsil ma'lumot uchun LICENSE faylini ko'ring.

## 🎉 Hissa Qo'shish

Pull request'lar xush kelibsiz! Katta o'zgarishlar uchun avval issue oching.

## 📝 Changelog

### v1.0.0 (2025-10-21)
- ✨ Dastlabki versiya
- 🤖 Telegram bot yaratildi
- 📊 Excel birlashtirish funksiyasi
- 🎨 Chiroyli interfeys
- 🚀 Render.com deploy qo'llab-quvvatlash

---

**Yaratilgan:** 2025-10-21  
**Muallif:** Your Name  
**Version:** 1.0.0

🌟 **Agar loyiha yoqsa, GitHub'da star bering!**

