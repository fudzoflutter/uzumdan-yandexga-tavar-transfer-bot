"""
Excel File Processor
Handles merging of Uzum stock, prices, and Yandex template files
"""

import pandas as pd
from openpyxl import load_workbook
from openpyxl.utils.dataframe import dataframe_to_rows
import os
import logging

logger = logging.getLogger(__name__)


def process_excel_files(stock_path, prices_path, yandex_path, output_path):
    """
    Process and merge Excel files
    
    Args:
        stock_path: Path to stock.xlsx file
        prices_path: Path to products-prices.xlsx file
        yandex_path: Path to yandex.xlsx template file
        output_path: Path to save output file
    
    Returns:
        dict: Result with success status and details
    """
    try:
        logger.info("Starting Excel file processing...")
        
        # 1. Read stock file
        logger.info(f"Reading stock file: {stock_path}")
        stock_df = pd.read_excel(stock_path, sheet_name='Список товаров')
        logger.info(f"Stock data: {stock_df.shape[0]} rows")
        
        # 2. Read prices file
        logger.info(f"Reading prices file: {prices_path}")
        prices_df = pd.read_excel(prices_path, sheet_name='Sheet0')
        logger.info(f"Prices data: {prices_df.shape[0]} rows")
        
        # 3. Read yandex template
        logger.info(f"Reading Yandex template: {yandex_path}")
        yandex_template = pd.read_excel(yandex_path, sheet_name="Mahsulotlar ro'yxati", header=1)
        logger.info(f"Yandex template: {yandex_template.shape[1]} columns")
        
        # 4. Merge stock and prices data
        logger.info("Merging stock and prices data...")
        merged_df = stock_df.merge(
            prices_df,
            left_on='SKU_ID',
            right_on='SKU_id',
            how='inner'
        )
        logger.info(f"Merged data: {merged_df.shape[0]} rows")
        
        if merged_df.empty:
            return {
                'success': False,
                'error': 'SKU bo\'yicha mos ma\'lumot topilmadi. Iltimos, fayllarni tekshiring.'
            }
        
        # 5. Create output DataFrame with template columns
        output_df = pd.DataFrame(columns=yandex_template.columns)
        
        # 6. Map data to Yandex template columns
        logger.info("Mapping data to Yandex template...")
        
        # Main fields
        output_df['Sizning SKU *'] = merged_df['SKU_ID']
        output_df['Mahsulot nomi *'] = merged_df['Название товара\nTovarning nomi']
        output_df['Shtrixkod *'] = merged_df['Штрихкод\nShtrixkod']
        
        # Price fields
        output_df['Narxi *'] = merged_df['Цена продажи (сум)']
        output_df['Chizilgan narx'] = merged_df['Цена до скидки (сум)']
        output_df['Valyuta *'] = 'UZS'  # All rows get UZS
        
        # Empty mandatory fields (to be filled manually later)
        output_df['Rasmga havola *'] = ''
        output_df['Mahsulot tavsifi *'] = ''
        output_df['Bozordagi kategoriya *'] = ''
        output_df['Brend *'] = ''
        
        # 7. Write to Excel file using openpyxl to preserve template format
        logger.info(f"Writing output file: {output_path}")
        
        # Load Yandex template workbook
        wb = load_workbook(yandex_path)
        ws = wb["Mahsulotlar ro'yxati"]
        
        # Delete existing data rows (keep header rows 1 and 2)
        if ws.max_row > 2:
            ws.delete_rows(3, ws.max_row - 2)
        
        # Write new data starting from row 3
        for r_idx, row in enumerate(dataframe_to_rows(output_df, index=False, header=False), start=3):
            for c_idx, value in enumerate(row, start=1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        
        # Save workbook
        wb.save(output_path)
        logger.info("File saved successfully!")
        
        # Get file size
        file_size = os.path.getsize(output_path)
        file_size_kb = file_size / 1024
        
        if file_size_kb < 1024:
            file_size_str = f"{file_size_kb:.1f} KB"
        else:
            file_size_str = f"{file_size_kb/1024:.1f} MB"
        
        # Return success result
        return {
            'success': True,
            'total_products': len(output_df),
            'filled_columns': 6,  # SKU, Name, Barcode, Price, Discount, Currency
            'file_size': file_size_str,
            'output_path': output_path
        }
        
    except FileNotFoundError as e:
        logger.error(f"File not found: {e}")
        return {
            'success': False,
            'error': f'Fayl topilmadi: {str(e)}'
        }
    
    except KeyError as e:
        logger.error(f"Column not found: {e}")
        return {
            'success': False,
            'error': f'Kerakli ustun topilmadi: {str(e)}. Iltimos, to\'g\'ri fayl yuborgan ekanligingizni tekshiring.'
        }
    
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return {
            'success': False,
            'error': f'Kutilmagan xatolik: {str(e)}'
        }


def validate_excel_file(file_path, expected_sheet):
    """
    Validate Excel file structure
    
    Args:
        file_path: Path to Excel file
        expected_sheet: Expected sheet name
    
    Returns:
        tuple: (is_valid, error_message)
    """
    try:
        xl = pd.ExcelFile(file_path)
        
        if expected_sheet not in xl.sheet_names:
            return False, f"'{expected_sheet}' varag'i topilmadi. Mavjud varaqlar: {', '.join(xl.sheet_names)}"
        
        return True, None
        
    except Exception as e:
        return False, f"Faylni o'qishda xatolik: {str(e)}"

