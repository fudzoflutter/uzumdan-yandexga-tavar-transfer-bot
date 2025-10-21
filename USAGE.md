# 📖 Foydalanish Qo'llanmasi

Bu qo'llanma Uzum & Yandex Excel Birlashtirish Boti bilan qanday ishlashni bosqichma-bosqich tushuntiradi.

## 🎯 Bot Nima Qiladi?

Bot uchta Excel faylni qabul qiladi va ularni birlashtirib, Yandex Marketplace uchun tayyor fayl yaratadi:

1. **Uzum - Tovarlar ro'yxati** (stock.xlsx)
2. **Uzum - Narxlar** (products-prices.xlsx)
3. **Yandex shabloni** (yandex.xlsx)

→ **Natija:** Tayyor Excel fayl (yandex_mahsulotlar_YYYY-MM-DD_HH-MM.xlsx)

## 🚀 Boshlash

### 1. Botni topish

Telegram'da botingizni qidiring yoki BotFather'dan kelgan linkni bosing:
```
@uzum_yandex_excel_bot
```

### 2. Botni ishga tushirish

Botga `/start` buyrug'ini yuboring:

<img src="https://via.placeholder.com/600x400/4CAF50/FFFFFF?text=Start+Screen" alt="Start Screen" width="500"/>

Bot sizga xush kelibsiz xabari va tugmalarni ko'rsatadi:
- 🚀 **Boshlash** - Birlashtirish jarayonini boshlash
- ❓ **Yordam** - Ko'rsatmalarni ko'rish

## 📤 Fayllarni Yuklash

### Qadam 1: Birlashtirish jarayonini boshlash

`/merge` buyrug'ini yuboring yoki "🚀 Boshlash" tugmasini bosing.

### Qadam 2: Birinchi fayl - Tovarlar ro'yxati

Bot sizdan **ombordagi tovarlar ro'yxati** faylini so'raydi:

```
📤 Birinchi qadam
📊 Iltimos, ombordagi tovarlar ro'yxati faylini yuboring.

Fayl nomi: stock.xlsx
Varaq: "Список товаров"
O'z ichiga oladi: SKU_ID, mahsulot nomi, shtrixkod
```

**Fayl tayyorlash:**

1. Uzum platformasidan stock.xlsx faylini yuklab oling
2. Faylda "Список товаров" varag'i borligini tekshiring
3. Telegram'da "📎" (clip) belgisini bosing
4. Faylni tanlang va yuboring

✅ **To'g'ri fayl:**
- Format: .xlsx
- Varaq: "Список товаров"
- Ustunlar: SKU_ID, mahsulot nomi, shtrixkod

❌ **Xato:**
- .csv, .xls formatlar
- Noto'g'ri varaq nomi
- Ustunlar yo'q

### Qadam 3: Ikkinchi fayl - Narxlar

Bot tasdiqlash xabarini yuboradi va **narxlar** faylini so'raydi:

```
✅ Tovarlar ro'yxati qabul qilindi!

📤 Ikkinchi qadam
💰 Iltimos, narxlar faylini yuboring.

Fayl nomi: products-prices.xlsx
Varaq: "Sheet0"
O'z ichiga oladi: SKU_id, narxlar, chegirmalar
```

**Fayl tayyorlash:**

1. Uzum platformasidan products-prices.xlsx faylini yuklab oling
2. Faylda "Sheet0" varag'i borligini tekshiring
3. Faylni yuboring

✅ **To'g'ri fayl:**
- Format: .xlsx
- Varaq: "Sheet0"
- Ustunlar: SKU_id, narxlar, chegirmalar

### Qadam 4: Uchinchi fayl - Yandex shabloni

Bot yana tasdiqlaydi va **Yandex shabloni** ni so'raydi:

```
✅ Narxlar fayli qabul qilindi!

📤 Uchinchi qadam
📋 Iltimos, Yandex shabloni faylini yuboring.

Fayl nomi: yandex.xlsx
Varaq: "Mahsulotlar ro'yxati"
```

**Fayl tayyorlash:**

1. Yandex Marketplace'dan shablon faylini yuklab oling
2. Faylda "Mahsulotlar ro'yxati" varag'i borligini tekshiring
3. Faylni yuboring

✅ **To'g'ri fayl:**
- Format: .xlsx
- Varaq: "Mahsulotlar ro'yxati"
- Yandex rasmiy shabloni

## ⚙️ Birlashtirish Jarayoni

Uchinchi faylni yuborganingizdan keyin:

```
⚙️ Fayllar birlashtirilyapti...

⏳ Iltimos, kuting. Bu bir necha soniya davom etadi.
```

Bot avtomatik:
1. Fayllarni o'qiydi
2. Ma'lumotlarni tekshiradi
3. SKU bo'yicha birlashtirladi
4. Yandex shablon ustunlariga joylaydi
5. Tayyor Excel fayl yaratadi

Bu jarayon 5-10 soniya davom etadi.

## 📊 Natija

Muvaffaqiyatli birlashtirish:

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

📝 Bo'sh qolgan majburiy maydonlar:
• Rasmga havola
• Mahsulot tavsifi
• Bozordagi kategoriya
• Brend

💡 Ushbu maydonlarni Excel'da qo'lda to'ldiring.

🚀 Yangi fayl uchun: /merge
```

Bot sizga tayyor Excel faylni yuboradi:
- **Fayl nomi:** `yandex_mahsulotlar_2025-10-21_16-30.xlsx`
- **Hajmi:** ~323 KB
- **Format:** Yandex'ga yuklashga tayyor

## 📥 Tayyor Fayldan Foydalanish

1. **Faylni yuklab oling:**
   - Telegram'da faylni bosing
   - "Download" / "Yuklab olish"

2. **Excel'da oching:**
   - Microsoft Excel yoki Google Sheets

3. **Bo'sh maydonlarni to'ldiring:**
   - **Rasmga havola** - Mahsulot rasmlarining URL'lari
   - **Mahsulot tavsifi** - Batafsil tavsif
   - **Bozordagi kategoriya** - Yandex kategoriyasi
   - **Brend** - Mahsulot brendi

4. **Tekshiring:**
   - Barcha majburiy ustunlar to'ldirilganini tekshiring
   - Narxlar to'g'riligini tasdiqlang

5. **Yandex'ga yuklang:**
   - Yandex Seller kabinetiga kiring
   - "Tovarlar" → "Import"
   - Faylni tanlang va yuklang

## ⚠️ Xatolar va Ularni Bartaraf Etish

### Xato: "SKU bo'yicha mos ma'lumot topilmadi"

```
❌ Xatolik yuz berdi!

📋 Xatolik: SKU bo'yicha mos ma'lumot topilmadi. 
Iltimos, fayllaringizni tekshiring.
```

**Sabablari:**
- stock.xlsx va products-prices.xlsx da turli SKU'lar
- SKU ustunlari noto'g'ri nomlangan
- Fayllarning birida ma'lumot yo'q

**Yechim:**
1. Ikkala faylda ham bir xil SKU'lar borligini tekshiring
2. Excel'da SKU ustunlarini solishtiring
3. Fayllarni qaytadan yuklab oling va urinib ko'ring

### Xato: "Kerakli ustun topilmadi"

```
❌ Xatolik yuz berdi!

📋 Xatolik: Kerakli ustun topilmadi: 'SKU_ID'. 
Iltimos, to'g'ri fayl yuborgan ekanligingizni tekshiring.
```

**Sabablari:**
- Noto'g'ri fayl yuborilgan
- Fayl strukturasi o'zgartirilgan
- Noto'g'ri varaq tanlangan

**Yechim:**
1. To'g'ri faylni yuborganingizni tekshiring
2. Faylda kerakli varaq borligini tasdiqlang
3. Fayl strukturasini o'zgartirmagan bo'ling

### Xato: "Faylni o'qishda xatolik"

```
❌ Xatolik yuz berdi!

📋 Xatolik: Faylni o'qishda xatolik: Invalid file format
```

**Sabablari:**
- Fayl buzilgan
- Fayl .xlsx formatida emas
- Fayl ochiq (boshqa dasturda)

**Yechim:**
1. Faylni qaytadan yuklab oling
2. .xlsx formatda ekanligini tekshiring
3. Faylni barcha dasturlarda yoping

### Bot javob bermayapti

**Sabablari:**
- Render.com'da bot uxlayapti (15 daqiqa ishlatilmagan)
- Internet aloqasi yo'q
- Bot xizmatida muammo

**Yechim:**
1. 30 soniya kuting (bot uyg'onadi)
2. Internetni tekshiring
3. `/start` buyrug'ini qaytadan yuboring
4. Admin bilan bog'laning

## 🎯 Maslahatlar

### 1. Fayllarni oldindan tayyorlang

Botni ishga tushirishdan oldin:
- ✅ 3 ta faylni yuklab oling
- ✅ Fayllar to'g'riligini tekshiring
- ✅ Kerakli varaqlar borligini tasdiqlang

### 2. Ketma-ketlikka rioya qiling

Bot fayllarni aniq tartibda so'raydi:
1. Stock (tovarlar)
2. Prices (narxlar)
3. Yandex (shablon)

### 3. Xato bo'lsa, qaytadan boshlang

Agar biror xato yuz bersa:
- `/cancel` - Jarayonni to'xtatish
- `/merge` - Qaytadan boshlash

### 4. Tayyor faylni tekshiring

Yuklashdan oldin:
- Faylni Excel'da oching
- Ma'lumotlarni ko'zdan kechiring
- Bo'sh maydonlarni to'ldiring

### 5. Fayllarni saqlab qoying

Kelajakda kerak bo'lishi mumkin:
- Asl fayllar (stock, prices)
- Tayyor fayllar (yandex_mahsulotlar_...)
- Backup nusxalari

## 📋 Buyruqlar Ro'yxati

| Buyruq | Tavsif | Qachon Ishlatish |
|--------|--------|-----------------|
| `/start` | Botni ishga tushirish | Birinchi safar yoki qaytadan boshlash |
| `/merge` | Yangi birlashtirish | Yangi fayllarni birlashtirish |
| `/help` | Yordam | Qo'llanma kerak bo'lganda |
| `/cancel` | Bekor qilish | Jarayonni to'xtatish |

## 🕐 Vaqt Jadvali

| Bosqich | Vaqt |
|---------|------|
| Fayllarni yuklash | 1-2 daqiqa |
| Birlashtirish | 5-10 soniya |
| Faylni yuklab olish | 5-10 soniya |
| Jami | ~2-3 daqiqa |

## ❓ Tez-tez So'raladigan Savollar

**1. Nechta mahsulot birlashtirish mumkin?**
- Cheklov yo'q. 10, 100 yoki 1000 mahsulot - farqi yo'q.

**2. Qaysi Excel versiyasini qo'llab-quvvatlaydi?**
- .xlsx format (Excel 2007+)
- .xls (eski format) qo'llab-quvvatlanmaydi

**3. CSV fayllarni yuborsa bo'ladimi?**
- Yo'q. Faqat .xlsx format qabul qilinadi.

**4. Bir necha marta birlashtirsa bo'ladimi?**
- Ha! `/merge` buyrug'ini istalgan vaqt ishlatish mumkin.

**5. Fayllar qayerga saqlanadi?**
- Bot fayllarni vaqtinchalik saqlaydi va ishlov bergandan keyin o'chiradi.
- Hech kim sizning fayllaringizni ko'ra olmaydi.

**6. Boshqa foydalanuvchilar mening ma'lumotlarimni ko'radimi?**
- Yo'q! Har bir foydalanuvchining ma'lumotlari alohida qayta ishlanadi.

**7. Botni offline ishlatsa bo'ladimi?**
- Yo'q. Bot internet orqali ishlaydi.

**8. Fayllar xavfsizmi?**
- Ha! Fayllar shifrlanган kanal orqali yuboriladi va ishlov berganidan keyin darhol o'chiriladi.

## 📞 Qo'llab-quvvatlash

Yordam kerakmi?

- 📖 README.md - To'liq dokumentatsiya
- 🚀 DEPLOY.md - Deploy qilish ko'rsatmalari
- 💬 Telegram: @yoursupport
- 📧 Email: support@example.com

---

✅ **Muvaffaqiyatli ishlashingizni tilaymiz!** 🎉

Agar qo'llanma foydali bo'lsa, do'stlaringizga ulashing! 🚀

