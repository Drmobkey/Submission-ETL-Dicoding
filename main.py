from utils.extract import scrape_main
from utils.transform import transform_data
from utils.load import load_to_csv, load_to_postgres, load_to_gsheets

def run_pipeline():
    print("=========================================")
    print("🚀 MEMULAI ETL PIPELINE")
    print("=========================================")
    
    # 1. EXTRACT
    print("\n[1/3] Menjalankan proses EXTRACT...")
    df_raw = scrape_main()
    print(f"-> Berhasil mengekstrak {len(df_raw)} baris data kotor.")
    
    if df_raw.empty:
        print("\n[!] Pipeline dihentikan karena tidak ada data yang diekstrak.")
        return

    # 2. TRANSFORM
    print("\n[2/3] Menjalankan proses TRANSFORM...")
    df_clean = transform_data(df_raw)
    print(f"-> Berhasil membersihkan data. Tersisa {len(df_clean)} baris data bersih.")
    
    if df_clean.empty:
        print("\n[!] Pipeline dihentikan karena data bersih kosong.")
        return

    # 3. LOAD
    print("\n[3/3] Menjalankan proses LOAD...")
    
    # a. Load ke CSV
    load_to_csv(df_clean)
    
    # b. Load ke PostgreSQL lokal (Docker)
    load_to_postgres(df_clean)
    
   # 3. LOAD
    print("\n[3/3] Menjalankan proses LOAD...")
    
    # a. Load ke CSV
    load_to_csv(df_clean)
    
    # b. Load ke PostgreSQL lokal (Docker)
    load_to_postgres(df_clean)
    
    # c. Load ke Google Sheets
    SPREADSHEET_ID = '1Udgkks__0PUg7rW0y4uVbgN8f1RMPsjH8eEwFLyvsUQ'
    load_to_gsheets(df_clean, SPREADSHEET_ID)

    print("\n=========================================")
    print("✅ ETL PIPELINE SELESAI")
    print("=========================================")

if __name__ == "__main__":
    run_pipeline()