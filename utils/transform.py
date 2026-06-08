import pandas as pd

def transform_data(df):
    if df.empty:
        print("Data kosong, tidak ada yang ditransformasi.")
        return df

    try:
        # 1. Hapus nilai null dan duplikat
        df = df.dropna()
        df = df.drop_duplicates()

        # 2. Hapus Invalid Data
        df = df[df['Title'] != 'Unknown Product']
        df = df[df['Price'] != 'Price Unavailable']
        df = df[~df['Rating'].astype(str).str.contains('Invalid Rating')]

        # 3. Membersihkan dan Mengubah Tipe Data
        
        # a. Price: Hilangkan $, ubah ke float, kalikan kurs Rp16.000, jadikan integer
        df['Price'] = df['Price'].astype(str).str.replace('$', '', regex=False)
        df['Price'] = (df['Price'].astype(float) * 16000).astype(int)

        # b. Rating: Hilangkan 'Rating: ⭐ ' dan ' / 5', jadikan float
        df['Rating'] = df['Rating'].astype(str).str.replace('Rating: ⭐ ', '', regex=False)
        df['Rating'] = df['Rating'].astype(str).str.replace(' / 5', '', regex=False)
        df['Rating'] = df['Rating'].astype(float)

        # c. Colors: Ambil angkanya saja dengan menghilangkan kata ' Colors', jadikan integer
        df['Colors'] = df['Colors'].astype(str).str.replace(' Colors', '', regex=False).astype(int)

        # d. Size: Hilangkan kata 'Size: '
        df['Size'] = df['Size'].astype(str).str.replace('Size: ', '', regex=False).str.strip()

        # e. Gender: Hilangkan kata 'Gender: '
        df['Gender'] = df['Gender'].astype(str).str.replace('Gender: ', '', regex=False).str.strip()

        # Reset index agar rapi setelah ada baris yang dihapus
        df = df.reset_index(drop=True)
        
        return df

    except Exception as e:
        print(f"Terjadi kesalahan saat transformasi: {e}")
        return pd.DataFrame()

# Blok pengujian lokal
if __name__ == "__main__":
    from extract import scrape_main
    
    print("Mengambil sampel data...")
    df_raw = scrape_main()
    
    print("\n--- DATA SEBELUM TRANSFORM ---")
    print(df_raw.head(3))
    
    print("\nMelakukan transformasi...")
    df_clean = transform_data(df_raw)
    
    print("\n--- DATA SETELAH TRANSFORM ---")
    print(df_clean.head(3))
    print("\nInfo Tipe Data:")
    print(df_clean.dtypes)