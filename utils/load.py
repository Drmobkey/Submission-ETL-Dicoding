import pandas as pd
from sqlalchemy import create_engine
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

def load_to_csv(df, filename='products.csv'):
    try:
        df.to_csv(filename, index=False)
        print(f"[SUCCESS] Data berhasil disimpan ke {filename}")
    except Exception as e:
        print(f"[ERROR] Gagal menyimpan CSV: {e}")

def load_to_postgres(df, db_url='postgresql+psycopg2://postgres:postgres@localhost:5432/mydb', table_name='fashion_products'):
    try:
        engine = create_engine(db_url)
        df.to_sql(table_name, engine, if_exists='replace', index=False)
        print(f"[SUCCESS] Data berhasil disimpan ke PostgreSQL tabel '{table_name}'")
    except Exception as e:
        print(f"[ERROR] Gagal menyimpan ke PostgreSQL: {e}")

def load_to_gsheets(df, spreadsheet_id, range_name='Sheet1!A1'):
    try:
        # Konfigurasi Google Sheets API
        SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
        SERVICE_ACCOUNT_FILE = 'google-sheets-api.json'
        
        creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
        service = build('sheets', 'v4', credentials=creds)
        
        # Persiapkan data dari DataFrame ke format list of lists
        # Tambahkan header kolom sebagai baris pertama
        data = [df.columns.values.tolist()] + df.values.tolist()
        
        # Format payload
        body = {
            'values': data
        }
        
        # Eksekusi API (Clear sheet terlebih dahulu, lalu Update)
        sheet = service.spreadsheets()
        sheet.values().clear(spreadsheetId=spreadsheet_id, range='Sheet1').execute()
        result = sheet.values().update(
            spreadsheetId=spreadsheet_id, 
            range=range_name,
            valueInputOption='USER_ENTERED', 
            body=body
        ).execute()
        
        print(f"[SUCCESS] Data berhasil disimpan ke Google Sheets. {result.get('updatedCells')} sel diperbarui.")
    except Exception as e:
        print(f"[ERROR] Gagal menyimpan ke Google Sheets: {e}")