# 🤖 Uzum & Yandex Excel Birlashtirish Boti

## 🎯 Bot haqida

Bu professional Telegram bot Uzum va Yandex marketplace platformalari bilan ishlashni osonlashtiradi. Bot uchta Excel faylni qabul qiladi va ularni avtomatik birlashtirgan holda Yandex uchun tayyor fayl yaratadi.

## ✨ Imkoniyatlar

- 🚀 **Tez ishlaydi** - 5-10 soniyada birlashtiradi
- 🎨 **Chiroyli dizayn** - Tushunarli interfeys va emoji'lar
- ✅ **Xatoliklarni handle qiladi** - To'liq xato xabarlari
- 📊 **Statistika** - Natija haqida batafsil ma'lumot
- 🔒 **Xavfsiz** - Fayllar shifrlanadi va avtomatik o'chiriladi
- 🌐 **24/7 ishlaydi** - Render.com'da bepul hosting

## 📥 Kerakli fayllar

| # | Fayl | Varaq | Tarkib |
|---|------|-------|--------|
| 1 | `stock.xlsx` | "Список товаров" | SKU_ID, mahsulot nomi, shtrixkod |
| 2 | `products-prices.xlsx` | "Sheet0" | SKU_id, narxlar, chegirmalar |
| 3 | `yandex.xlsx` | "Mahsulotlar ro'yxati" | Shablon strukturasi |

## 🎁 Natija

Bot quyidagi maydonlarni avtomatik to'ldiradi:

✅ **To'ldiriladi:**
- Sizning SKU *
- Mahsulot nomi *
- Shtrixkod *
- Narxi *
- Chizilgan narx
- Valyuta * (UZS)

📝 **Qo'lda to'ldirish kerak:**
- Rasmga havola *
- Mahsulot tavsifi *
- Bozordagi kategoriya *
- Brend *

## 🚀 Tezkor Boshlash

### 1. Telegram Bot Yaratish

```bash
# Telegram'da @BotFather ga o'ting
/newbot
# Bot nomini kiriting: Uzum Yandex Excel Bot
# Username kiriting: uzum_yandex_excel_bot
# Tokenni saqlang!
```

### 2. Loyihani GitHub'ga Yuklash

```bash
cd excel_merge_bot
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/USERNAME/uzum-yandex-excel-bot.git
git push -u origin main
```

### 3. Render.com'ga Deploy Qilish

1. **Render.com** ga kiring: https://render.com
2. **"New +"** → **"Web Service"**
3. **GitHub** repository'ni ulang
4. Sozlamalar:
   - **Name:** `uzum-yandex-excel-bot`
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python bot.py`
   - **Environment Variable:**
     - Key: `TELEGRAM_BOT_TOKEN`
     - Value: `<sizning_bot_tokeningiz>`
5. **"Create Web Service"** ni bosing

### 4. Test Qiling

```
# Telegram'da botingizni toping
@uzum_yandex_excel_bot

# Start buyrug'ini yuboring
/start

# Fayllarni birlashtirish
/merge
```

## 📁 Fayl Strukturasi

```
excel_merge_bot/
│
├── 📄 bot.py                 # Asosiy Telegram bot
├── 📄 excel_processor.py     # Excel birlashtirish logikasi
├── 📄 requirements.txt       # Python kutubxonalari
├── 📄 start.sh              # Ishga tushirish skripti
├── 📄 test_processor.py     # Test skripti
├── 📄 env.example           # Environment o'zgaruvchilar
├── 📄 .gitignore           # Git ignore qoidalari
│
├── 📖 README.md             # Inglizcha dokumentatsiya
├── 📖 README_UZ.md          # O'zbekcha dokumentatsiya
├── 📖 USAGE.md              # Foydalanish qo'llanmasi
├── 📖 DEPLOY.md             # Deploy qilish qo'llanmasi
└── 📖 LICENSE               # MIT litsenziya
```

## 🛠 Lokal Test Qilish

```bash
# Virtual environment yaratish
python -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate  # Windows

# Kutubxonalarni o'rnatish
pip install -r requirements.txt

# Environment o'zgaruvchisini sozlash
export TELEGRAM_BOT_TOKEN="your_bot_token"

# Botni ishga tushirish
python bot.py
```

## 📱 Botdan Foydalanish

### Buyruqlar:

| Buyruq | Tavsif |
|--------|--------|
| `/start` | Botni ishga tushirish |
| `/merge` | Fayllarni birlashtirish |
| `/help` | Yordam olish |
| `/cancel` | Jarayonni bekor qilish |

### Qadamlar:

1. `/merge` - Birlashtirish boshlash
2. 📤 Stock.xlsx - Tovarlar ro'yxati yuborish
3. 📤 Products-prices.xlsx - Narxlar yuborish
4. 📤 Yandex.xlsx - Shablon yuborish
5. ⏳ Kutish (5-10 soniya)
6. 📥 Tayyor faylni olish

## 🎨 Bot Xususiyatlari

### Chiroyli Interfeys

```
🎉 Xush kelibsiz!

🤖 Uzum & Yandex Excel Birlashtirish Boti

📋 Men nima qilaman?
Bu bot Uzum platformasidagi tovarlar ro'yxati va narxlar 
fayllarini Yandex shabloni bilan birlashtiradi.

✨ Boshlash uchun /merge buyrug'ini yuboring!
```

### To'liq Xato Xabarlari

```
❌ Xatolik yuz berdi!

📋 Xatolik: SKU bo'yicha mos ma'lumot topilmadi. 
Iltimos, fayllaringizni tekshiring.

💡 Iltimos, fayllaringizni tekshiring va qaytadan 
urinib ko'ring.

/merge - Qaytadan urinish
```

### Batafsil Statistika

```
🎉 Tayyor!

📊 Natija:
• Jami mahsulotlar: 74
• To'ldirilgan ustunlar: 6
• Fayl hajmi: 323.5 KB

✅ To'ldirilgan maydonlar:
• Sizning SKU
• Mahsulot nomi
• Shtrixkod
• Narxi
• Chizilgan narx
• Valyuta (UZS)
```

## 🔧 Texnik Tafsilotlar

### Texnologiyalar:

- **Python 3.11+** - Asosiy til
- **python-telegram-bot 20.7** - Telegram API
- **pandas 2.1.4** - Excel qayta ishlash
- **openpyxl 3.1.2** - Excel fayllar

### Ishlash Printsipi:

```
User → Bot
  ↓
Bot → 3 fayl qabul qiladi
  ↓
Excel → O'qish va validatsiya
  ↓
Pandas → SKU bo'yicha merge
  ↓
OpenPyXL → Yandex shabloniga yozish
  ↓
Bot → Tayyor faylni yuborish
  ↓
Cleanup → Temp fayllarni o'chirish
```

## 📊 Render.com Free Plan

| Parametr | Qiymat | Izoh |
|----------|--------|------|
| Narx | **$0/month** | 100% bepul |
| RAM | 512 MB | Bot uchun yetarli |
| CPU | Shared | Normal tezlik |
| Bandwidth | 100 GB/month | Ko'p foydalanuvchi |
| Storage | Ephemeral | Vaqtinchalik fayllar |
| Sleep | 15 min inactivity | Auto wake on request |

## ⚠️ Tez-tez So'raladigan Savollar

### 1. Bot bepul ishlaydi?

Ha! Render.com'ning Free plan'i butunlay bepul. Faqat bot 15 daqiqa ishlatilmasa uxlaydi, lekin birinchi xabar kelganda avtomatik uyg'onadi.

### 2. Fayllar xavfsizmi?

Ha! Barcha fayllar:
- Telegram orqali shifrlangan kanal bilan yuboriladi
- Serverda vaqtinchalik saqlanadi
- Ishlov berganidan keyin darhol o'chiriladi
- Hech kim sizning fayllaringizni ko'ra olmaydi

### 3. Qancha mahsulot birlashtirsa bo'ladi?

Cheklov yo'q. 10, 100, 1000 yoki undan ko'p mahsulot - barisi qo'llab-quvvatlanadi.

### 4. CSV fayllar bilan ishlaydimi?

Yo'q. Faqat .xlsx (Excel 2007+) format qo'llab-quvvatlanadi.

### 5. Bot offline ishlaydimi?

Yo'q. Bot internet orqali ishlaydi va Render.com serverida joylashgan.

### 6. Bir necha kishi bir vaqtda ishlatsa bo'ladimi?

Ha! Har bir foydalanuvchining ma'lumotlari alohida qayta ishlanadi.

### 7. Bot qaysi tillarda ishlaydi?

Hozircha faqat o'zbek va rus tillarida. Ingliz tilini qo'shish oson.

### 8. Kodni o'zgartirsa bo'ladimi?

Albatta! Bot ochiq kodli (MIT litsenziya). O'zgartirishlar GitHub'ga push qilganingizdan keyin Render avtomatik yangilaydi.

## 🐛 Xatolarni Bartaraf Etish

### Bot javob bermayapti

**Tekshiring:**
1. Render.com'da service ishlayotganini
2. Logs'da xato borligini
3. TELEGRAM_BOT_TOKEN to'g'riligini

**Yechim:**
- 30 soniya kuting (bot uyg'onadi)
- Render'da "Manual Deploy" qiling
- Service'ni restart qiling

### SKU topilmadi xatosi

**Sabab:**
- stock.xlsx va products-prices.xlsx da turli SKU'lar

**Yechim:**
- Excel'da SKU ustunlarini solishtiring
- Ikkala faylda ham bir xil SKU borligini tekshiring

### Fayl o'qilmayapti

**Sabab:**
- Fayl buzilgan yoki noto'g'ri format

**Yechim:**
- Faylni qaytadan yuklab oling
- .xlsx formatda ekanligini tekshiring
- Fayl ochilishini Excel'da tekshiring

## 📞 Qo'llab-quvvatlash

- 📖 **Dokumentatsiya:** README.md, USAGE.md, DEPLOY.md
- 💬 **Telegram:** @yoursupport
- 📧 **Email:** support@example.com
- 🐛 **GitHub Issues:** [Issues sahifasi]

## 🤝 Hissa Qo'shish

Botni yaxshilash uchun:

1. Fork qiling
2. Feature branch yarating (`git checkout -b feature/AmazingFeature`)
3. Commit qiling (`git commit -m 'Add some AmazingFeature'`)
4. Push qiling (`git push origin feature/AmazingFeature`)
5. Pull Request oching

## 📄 Litsenziya

MIT License - batafsil ma'lumot uchun [LICENSE](LICENSE) faylini ko'ring.

## 🎉 Minnatdorchilik

- **Telegram Bot API** - python-telegram-bot jamoasiga
- **Pandas** - Ma'lumotlarni qayta ishlash uchun
- **OpenPyXL** - Excel bilan ishlash uchun
- **Render.com** - Bepul hosting uchun

## 📈 Kelajak Rejalar

- [ ] Ko'p tillar qo'llab-quvvatlash (ingliz, rus, o'zbek)
- [ ] CSV import/export
- [ ] Batch processing (ko'p fayllar)
- [ ] Ma'lumotlar validatsiyasi
- [ ] Rasm yuklash qo'llab-quvvatlash
- [ ] Webhook support (polling o'rniga)
- [ ] Database integration
- [ ] Web dashboard

## 📊 Versiya Tarixi

### v1.0.0 (2025-10-21)

✨ **Dastlabki versiya**

- 🤖 Telegram bot yaratildi
- 📊 Excel birlashtirish funksiyasi
- 🎨 Chiroyli interfeys
- ✅ To'liq xatoliklarni qayta ishlash
- 🚀 Render.com deploy qo'llab-quvvatlash
- 📖 To'liq dokumentatsiya

---

**Yaratilgan:** 2025-10-21  
**Versiya:** 1.0.0  
**Litsenziya:** MIT  

🌟 **Agar loyiha yoqsa, GitHub'da star bering!** ⭐

💬 **Savollaringiz bormi? Issue oching!** 🚀

