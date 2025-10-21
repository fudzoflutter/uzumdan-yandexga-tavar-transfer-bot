"""
Test script for Excel processor
Run this to test the Excel processing logic without the bot
"""

import os
from excel_processor import process_excel_files

def test_excel_processing():
    """Test the Excel processing with sample files"""
    
    print("="*80)
    print("EXCEL PROCESSOR TEST")
    print("="*80)
    
    # Define file paths
    stock_file = input("\nStock.xlsx fayl yo'li: ").strip()
    prices_file = input("Products-prices.xlsx fayl yo'li: ").strip()
    yandex_file = input("Yandex.xlsx fayl yo'li: ").strip()
    output_file = "test_output.xlsx"
    
    # Check if files exist
    print("\n" + "-"*80)
    print("Fayllarni tekshirish...")
    print("-"*80)
    
    files = {
        'Stock': stock_file,
        'Prices': prices_file,
        'Yandex': yandex_file
    }
    
    all_exist = True
    for name, path in files.items():
        if os.path.exists(path):
            print(f"✅ {name}: topildi")
        else:
            print(f"❌ {name}: topilmadi - {path}")
            all_exist = False
    
    if not all_exist:
        print("\n❌ Ba'zi fayllar topilmadi. Iltimos, to'g'ri yo'llarni kiriting.")
        return
    
    # Process files
    print("\n" + "-"*80)
    print("Fayllarni qayta ishlash...")
    print("-"*80)
    
    result = process_excel_files(stock_file, prices_file, yandex_file, output_file)
    
    # Display result
    print("\n" + "="*80)
    print("NATIJA")
    print("="*80)
    
    if result['success']:
        print("✅ Muvaffaqiyatli!")
        print(f"\n📊 Jami mahsulotlar: {result['total_products']}")
        print(f"📋 To'ldirilgan ustunlar: {result['filled_columns']}")
        print(f"💾 Fayl hajmi: {result['file_size']}")
        print(f"📁 Natija fayl: {result['output_path']}")
        
        print("\n✨ Tayyor faylni oching va tekshiring:")
        print(f"   {output_file}")
    else:
        print("❌ Xatolik yuz berdi!")
        print(f"\n📋 Xatolik: {result['error']}")
    
    print("\n" + "="*80)


if __name__ == '__main__':
    try:
        test_excel_processing()
    except KeyboardInterrupt:
        print("\n\n❌ Test bekor qilindi.")
    except Exception as e:
        print(f"\n\n❌ Kutilmagan xatolik: {e}")

