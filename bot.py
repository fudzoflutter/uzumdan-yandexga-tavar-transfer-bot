"""
🤖 Uzum & Yandex Excel Birlashtirish Boti
Professional Telegram bot for merging Excel files
"""

import os
import logging
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
    ConversationHandler
)
from excel_processor import process_excel_files
import tempfile
from datetime import datetime

# Logging sozlamalari
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Conversation states
STOCK_FILE, PRICES_FILE, YANDEX_FILE = range(3)

# User data storage
user_files = {}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start command handler"""
    user = update.effective_user
    
    welcome_message = f"""
🎉 <b>Xush kelibsiz, {user.first_name}!</b>

🤖 <b>Uzum & Yandex Excel Birlashtirish Boti</b>

📋 <b>Men nima qilaman?</b>
Bu bot Uzum platformasidagi tovarlar ro'yxati va narxlar fayllarini 
Yandex shabloni bilan birlashtiradi va tayyor Excel fayl yaratadi.

📥 <b>Kerakli fayllar:</b>
1️⃣ Ombordagi tovarlar ro'yxati (stock.xlsx)
2️⃣ Tovarlar narxlari (products-prices.xlsx)
3️⃣ Yandex shabloni (yandex.xlsx)

✨ <b>Boshlash uchun /merge buyrug'ini yuboring!</b>

💡 <b>Yordam uchun:</b> /help
"""
    
    keyboard = [
        [InlineKeyboardButton("🚀 Boshlash", callback_data="start_merge")],
        [InlineKeyboardButton("❓ Yordam", callback_data="help")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        welcome_message,
        parse_mode='HTML',
        reply_markup=reply_markup
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Help command handler"""
    help_text = """
📚 <b>Yordam va Ko'rsatmalar</b>

<b>Qadamlar:</b>

1️⃣ <b>Birinchi fayl - Tovarlar ro'yxati</b>
   • Uzum platformasidan yuklab olingan stock.xlsx fayli
   • "Список товаров" varag'i bo'lishi kerak
   • SKU_ID, mahsulot nomi, shtrixkod ma'lumotlarini o'z ichiga oladi

2️⃣ <b>Ikkinchi fayl - Narxlar</b>
   • products-prices.xlsx fayli
   • SKU_id, narxlar va chegirmalar ma'lumotlari

3️⃣ <b>Uchinchi fayl - Yandex shabloni</b>
   • yandex.xlsx fayli
   • "Mahsulotlar ro'yxati" varag'i bo'lishi kerak

<b>Natija:</b>
✅ Tayyor Excel fayl - barcha ma'lumotlar birlashtirilgan
✅ Yandex platformasiga yuklashga tayyor
✅ 74 ta mahsulot (SKU bo'yicha birlashtirish)

<b>Buyruqlar:</b>
/start - Botni ishga tushirish
/merge - Yangi birlashtirish boshlash
/cancel - Jarayonni bekor qilish
/help - Yordam

❓ <b>Savol-javoblar:</b>
• Qanday formatda fayl yuborish kerak? - .xlsx (Excel)
• Nechta fayl kerak? - 3 ta fayl ketma-ket
• Jarayon qancha vaqt oladi? - 5-10 soniya

📞 <b>Muammo bo'lsa:</b> @jmINCIDE
"""
    
    keyboard = [
        [InlineKeyboardButton("🚀 Boshlash", callback_data="start_merge")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.message:
        await update.message.reply_text(help_text, parse_mode='HTML', reply_markup=reply_markup)
    else:
        await update.callback_query.message.reply_text(help_text, parse_mode='HTML', reply_markup=reply_markup)


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle button callbacks"""
    query = update.callback_query
    await query.answer()
    
    if query.data == "start_merge":
        return await start_merge(update, context)
    elif query.data == "help":
        return await help_command(update, context)


async def start_merge(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start the merge process"""
    user_id = update.effective_user.id
    user_files[user_id] = {}
    
    message = """
📤 <b>Fayl yuklash jarayoni boshlandi!</b>

<b>1️⃣ Birinchi qadam</b>
📊 Iltimos, <b>ombordagi tovarlar ro'yxati</b> faylini yuboring.

<b>Fayl nomi:</b> stock.xlsx
<b>Varaq:</b> "Список товаров"
<b>O'z ichiga oladi:</b> SKU_ID, mahsulot nomi, shtrixkod

⏳ Faylni kutmoqdaman...

<i>Bekor qilish uchun /cancel</i>
"""
    
    if update.message:
        await update.message.reply_text(message, parse_mode='HTML')
    else:
        await update.callback_query.message.reply_text(message, parse_mode='HTML')
    
    return STOCK_FILE


async def receive_stock_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Receive stock.xlsx file"""
    user_id = update.effective_user.id
    
    if not update.message.document:
        await update.message.reply_text(
            "❌ Iltimos, fayl yuboring! (Excel .xlsx formatida)",
            parse_mode='HTML'
        )
        return STOCK_FILE
    
    file = await update.message.document.get_file()
    
    # Create temp directory for this user
    temp_dir = tempfile.mkdtemp()
    stock_path = os.path.join(temp_dir, 'stock.xlsx')
    
    await file.download_to_drive(stock_path)
    
    user_files[user_id]['stock'] = stock_path
    user_files[user_id]['temp_dir'] = temp_dir
    
    message = """
✅ <b>Tovarlar ro'yxati qabul qilindi!</b>

<b>2️⃣ Ikkinchi qadam</b>
💰 Iltimos, <b>narxlar</b> faylini yuboring.

<b>Fayl nomi:</b> products-prices.xlsx
<b>Varaq:</b> "Sheet0"
<b>O'z ichiga oladi:</b> SKU_id, narxlar, chegirmalar

⏳ Faylni kutmoqdaman...
"""
    
    await update.message.reply_text(message, parse_mode='HTML')
    return PRICES_FILE


async def receive_prices_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Receive products-prices.xlsx file"""
    user_id = update.effective_user.id
    
    if not update.message.document:
        await update.message.reply_text(
            "❌ Iltimos, fayl yuboring! (Excel .xlsx formatida)",
            parse_mode='HTML'
        )
        return PRICES_FILE
    
    file = await update.message.document.get_file()
    
    temp_dir = user_files[user_id]['temp_dir']
    prices_path = os.path.join(temp_dir, 'products-prices.xlsx')
    
    await file.download_to_drive(prices_path)
    
    user_files[user_id]['prices'] = prices_path
    
    message = """
✅ <b>Narxlar fayli qabul qilindi!</b>

<b>3️⃣ Uchinchi qadam</b>
📋 Iltimos, <b>Yandex shabloni</b> faylini yuboring.

<b>Fayl nomi:</b> yandex.xlsx
<b>Varaq:</b> "Mahsulotlar ro'yxati"
<b>Vazifasi:</b> Shablon strukturasi

⏳ Faylni kutmoqdaman...
"""
    
    await update.message.reply_text(message, parse_mode='HTML')
    return YANDEX_FILE


async def receive_yandex_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Receive yandex.xlsx file and process all files"""
    user_id = update.effective_user.id
    
    if not update.message.document:
        await update.message.reply_text(
            "❌ Iltimos, fayl yuboring! (Excel .xlsx formatida)",
            parse_mode='HTML'
        )
        return YANDEX_FILE
    
    file = await update.message.document.get_file()
    
    temp_dir = user_files[user_id]['temp_dir']
    yandex_path = os.path.join(temp_dir, 'yandex.xlsx')
    
    await file.download_to_drive(yandex_path)
    
    user_files[user_id]['yandex'] = yandex_path
    
    # Show processing message
    processing_msg = await update.message.reply_text(
        "⚙️ <b>Fayllar birlashtirilyapti...</b>\n\n"
        "⏳ Iltimos, kuting. Bu bir necha soniya davom etadi.",
        parse_mode='HTML'
    )
    
    try:
        # Process files
        stock_path = user_files[user_id]['stock']
        prices_path = user_files[user_id]['prices']
        output_path = os.path.join(temp_dir, 'yandex_mahsulotlar_tayyor.xlsx')
        
        result = process_excel_files(stock_path, prices_path, yandex_path, output_path)
        
        if result['success']:
            # Send result file
            await processing_msg.edit_text(
                "✅ <b>Birlashtirish muvaffaqiyatli tugadi!</b>\n\n"
                "📤 Tayyor faylni yubormoqdaman...",
                parse_mode='HTML'
            )
            
            # Generate timestamp
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
            filename = f"yandex_mahsulotlar_{timestamp}.xlsx"
            
            with open(output_path, 'rb') as f:
                await update.message.reply_document(
                    document=f,
                    filename=filename,
                    caption=f"""
🎉 <b>Tayyor!</b>

📊 <b>Natija:</b>
• Jami mahsulotlar: <b>{result['total_products']}</b>
• To'ldirilgan ustunlar: <b>{result['filled_columns']}</b>
• Fayl hajmi: <b>{result['file_size']}</b>

✅ <b>To'ldirilgan maydonlar:</b>
• Sizning SKU
• Mahsulot nomi
• Shtrixkod
• Narxi
• Chizilgan narx
• Valyuta (UZS)

📝 <b>Bo'sh qolgan majburiy maydonlar:</b>
• Rasmga havola
• Mahsulot tavsifi
• Bozordagi kategoriya
• Brend

💡 Ushbu maydonlarni Excel'da qo'lda to'ldiring.

🚀 <b>Yangi fayl uchun:</b> /merge
""",
                    parse_mode='HTML'
                )
            
            await processing_msg.delete()
            
        else:
            await processing_msg.edit_text(
                f"❌ <b>Xatolik yuz berdi!</b>\n\n"
                f"📋 Xatolik: {result['error']}\n\n"
                f"💡 Iltimos, fayllaringizni tekshiring va qaytadan urinib ko'ring.\n\n"
                f"/merge - Qaytadan urinish",
                parse_mode='HTML'
            )
    
    except Exception as e:
        logger.error(f"Error processing files: {e}")
        await processing_msg.edit_text(
            f"❌ <b>Kutilmagan xatolik!</b>\n\n"
            f"📋 Xatolik: {str(e)}\n\n"
            f"💡 Iltimos, qaytadan urinib ko'ring yoki admin bilan bog'laning.\n\n"
            f"/merge - Qaytadan urinish",
            parse_mode='HTML'
        )
    
    finally:
        # Cleanup temp files
        import shutil
        if user_id in user_files and 'temp_dir' in user_files[user_id]:
            try:
                shutil.rmtree(user_files[user_id]['temp_dir'])
            except:
                pass
            del user_files[user_id]
    
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Cancel the conversation"""
    user_id = update.effective_user.id
    
    # Cleanup
    import shutil
    if user_id in user_files and 'temp_dir' in user_files[user_id]:
        try:
            shutil.rmtree(user_files[user_id]['temp_dir'])
        except:
            pass
        del user_files[user_id]
    
    await update.message.reply_text(
        "❌ <b>Jarayon bekor qilindi.</b>\n\n"
        "🚀 Qaytadan boshlash uchun: /merge",
        parse_mode='HTML'
    )
    
    return ConversationHandler.END


def main():
    """Main function to run the bot"""
    # Load environment variables from .env file
    load_dotenv()
    
    # Get token from environment variable
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    
    if not token:
        logger.error("TELEGRAM_BOT_TOKEN environment variable is not set!")
        return
    
    # Create application
    application = Application.builder().token(token).build()
    
    # Conversation handler
    conv_handler = ConversationHandler(
        entry_points=[
            CommandHandler('merge', start_merge),
            CallbackQueryHandler(button_callback, pattern='^start_merge$')
        ],
        states={
            STOCK_FILE: [MessageHandler(filters.Document.ALL, receive_stock_file)],
            PRICES_FILE: [MessageHandler(filters.Document.ALL, receive_prices_file)],
            YANDEX_FILE: [MessageHandler(filters.Document.ALL, receive_yandex_file)],
        },
        fallbacks=[CommandHandler('cancel', cancel)],
    )
    
    # Add handlers
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('help', help_command))
    application.add_handler(CallbackQueryHandler(button_callback))
    application.add_handler(conv_handler)
    
    # Start bot
    logger.info("🤖 Bot ishga tushdi!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()

