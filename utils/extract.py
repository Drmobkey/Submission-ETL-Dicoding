import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def scrape_main():
    data = []
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    # Kita tetap jalankan 1 halaman dulu untuk testing
    for page in range(1, 51):
        if page == 1:
            url = "https://fashion-studio.dicoding.dev/"
        else:
            url = f"https://fashion-studio.dicoding.dev/page{page}"
            
        print(f"Mencoba scraping dari: {url} ...")
        
        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 1. Cari semua pembungkus produk
            cards = soup.find_all('div', class_='collection-card')
            
            for card in cards:
                # 2. Ekstrak Title
                title_elem = card.find('h3', class_='product-title')
                title = title_elem.text.strip() if title_elem else None
                
                # 3. Ekstrak Price
                price_elem = card.find('span', class_='price')
                price = price_elem.text.strip() if price_elem else None
                
                # 4. Ekstrak elemen-elemen di dalam tag <p>
                # Karena tidak ada class spesifik, kita ambil semua <p> dalam 1 kotak, lalu akses lewat index array-nya
                p_tags = card.find_all('p')
                
                # Gunakan pengecekan len() untuk menghindari error jika kebetulan tag <p>-nya kurang dari 4
                rating = p_tags[0].text.strip() if len(p_tags) > 0 else None
                colors = p_tags[1].text.strip() if len(p_tags) > 1 else None
                size   = p_tags[2].text.strip() if len(p_tags) > 2 else None
                gender = p_tags[3].text.strip() if len(p_tags) > 3 else None
                
                # 5. Tambahkan Timestamp (Syarat Mutlak Kriteria Advanced - 4 pts)
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # 6. Masukkan ke dalam list data
                data.append({
                    'Title': title,
                    'Price': price,
                    'Rating': rating,
                    'Colors': colors,
                    'Size': size,
                    'Gender': gender,
                    'timestamp': timestamp
                })
                
        except requests.exceptions.RequestException as e:
            print(f"Error saat mengambil data halaman {page}: {e}")
            
    # Ubah list dictionary menjadi Pandas DataFrame
    df = pd.DataFrame(data)
    return df

# Blok pengujian lokal
if __name__ == "__main__":
    df_hasil = scrape_main()
    print("\n--- HASIL SCRAPING 5 DATA PERTAMA ---")
    print(df_hasil.head())
    print(f"\nTotal data terambil: {len(df_hasil)}")