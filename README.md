# 🚀 Proyek ETL Pipeline: Data Scraping & Integrasi Multi-Platform

[![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-green?style=for-the-badge)](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
[![PostgreSQL](https://img.shields.io/badge/postgresql-%23316192.svg?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Google Sheets API](https://img.shields.io/badge/Google%20Sheets%20API-34A853?style=for-the-badge&logo=google-sheets&logoColor=white)](https://developers.google.com/sheets/api)
[![Pytest](https://img.shields.io/badge/pytest-%230A9EDC.svg?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.pytest.org/)

Repositori ini berisi implementasi **ETL (Extract, Transform, Load) Pipeline** otomatis berbasis Python. Sistem ini dirancang untuk mengambil data dari situs web e-commerce fashion, membersihkan serta mengubah formatnya, lalu menyimpannya secara simultan ke tiga media penyimpanan: berkas lokal **CSV**, basis data relasional **PostgreSQL**, dan lembar kerja cloud **Google Sheets**.

---

## 🛠️ Alur ETL (Extract, Transform, Load)

Proyek ini terbagi menjadi 3 komponen modular utama yang disimpan di dalam direktori [utils/](file:///d:/Koding/submission-pemda/utils):

### 1. 📥 Extract ([extract.py](file:///d:/Koding/submission-pemda/utils/extract.py))
- Melakukan scraping data secara otomatis dari total 50 halaman situs web [Dicoding Fashion Studio](https://fashion-studio.dicoding.dev/).
- Menggunakan `requests` dan `BeautifulSoup` untuk mengekstrak elemen produk:
  - **Title** (Nama Produk)
  - **Price** (Harga Produk)
  - **Rating** (Penilaian)
  - **Colors** (Pilihan Warna)
  - **Size** (Ukuran)
  - **Gender** (Kategori Gender)
- Setiap baris data diberi penanda waktu (`timestamp`) saat diekstraksi demi akurasi data.

### 2. ⚙️ Transform ([transform.py](file:///d:/Koding/submission-pemda/utils/transform.py))
- Membersihkan data mentah yang kotor menggunakan pustaka `pandas`:
  - Menghapus baris kosong (`null`) dan data duplikat.
  - Memfilter data tidak valid seperti produk bernama *"Unknown Product"*, harga *"Price Unavailable"*, atau penilaian dengan status *"Invalid Rating"*.
- Standardisasi dan konversi tipe data:
  - **Price**: Menghilangkan simbol `$`, dikonversi ke Rupiah dengan asumsi kurs **Rp16.000**, lalu dibulatkan menjadi tipe data Integer.
  - **Rating**: Menghapus teks bawaan (`Rating: ⭐ ` dan `/ 5`) lalu mengubah nilainya menjadi tipe data Float.
  - **Colors**: Mengambil nilai angka dari teks pilihan warna dan mengubahnya menjadi Integer.
  - **Size & Gender**: Membersihkan prefiks teks bawaan dan spasi yang tidak rapi.

### 3. 📤 Load ([load.py](file:///d:/Koding/submission-pemda/utils/load.py))
- Menyimpan data bersih ke tiga platform berbeda:
  - **CSV Lokal**: Menyimpan dataset akhir ke berkas [products.csv](file:///d:/Koding/submission-pemda/products.csv).
  - **PostgreSQL**: Menyimpan data ke tabel database `fashion_products` (mendukung Docker lokal) menggunakan `SQLAlchemy`.
  - **Google Sheets**: Mengunggah data secara langsung ke Google Spreadsheets menggunakan Google Sheets API (`googleapiclient`).

---

## 📂 Struktur Direktori Proyek

```text
submission-pemda/
│
├── utils/                     # Modul pendukung ETL
│   ├── __init__.py
│   ├── extract.py             # Fungsi untuk scraping website
│   ├── transform.py           # Fungsi untuk pembersihan & pemrosesan data
│   └── load.py                # Fungsi ekspor data (CSV, PostgreSQL, Google Sheets)
│
├── tests/                     # Berkas pengujian unit testing
│   ├── test_extract.py
│   ├── test_transform.py
│   └── test_load.py
│
├── main.py                    # Script runner utama ETL Pipeline
├── requirements.txt           # Daftar pustaka / dependensi Python
├── submission.txt             # Berkas instruksi eksekusi & tautan Google Sheets
├── .gitignore                 # Berkas filter git untuk mengabaikan file yang tidak diperlukan
└── README.md                  # Dokumentasi proyek (berkas ini)
```

---

## 🚀 Panduan Memulai & Instalasi

### 1. Prasyarat Sistem
Pastikan Anda telah memasang perangkat lunak berikut:
- **Python 3.8+**
- **Docker** (opsional, untuk menjalankan PostgreSQL lokal)
- Kredensial akun layanan Google API (`google-sheets-api.json`) yang disimpan pada root folder.

### 2. Kloning Repositori
```bash
git clone <URL_REPOSITORY_ANDA>
cd submission-pemda
```

### 3. Pengaturan Virtual Environment & Dependensi
```bash
# Membuat Virtual Environment
python3 -m venv venv

# Mengaktifkan Virtual Environment (Windows)
venv\Scripts\activate

# Mengaktifkan Virtual Environment (macOS/Linux)
source venv/bin/activate

# Memasang Dependensi
pip install -r requirements.txt
```

### 4. Menjalankan ETL Pipeline
Untuk menjalankan seluruh alur Extract, Transform, dan Load, jalankan skrip berikut:
```bash
python main.py
```

---

## 🧪 Pengujian Unit & Coverage Laporan

Proyek ini telah dilengkapi dengan unit test lengkap untuk memastikan kualitas dan keandalan data di setiap tahap ETL.

### Menjalankan Unit Test
```bash
pytest tests/
```

### Menjalankan Pengujian dengan Laporan Coverage
```bash
# Menjalankan tes dengan mengukur persentase coverage modul utils
coverage run --source=utils -m pytest tests/

# Menampilkan laporan di terminal
coverage report -m
```

---

## 📊 Integrasi Google Sheets

Data bersih hasil transformasi berhasil diunggah secara berkala ke Google Sheets. Anda dapat melihat hasil data yang telah terunggah pada tautan berikut:

🔗 **[Tautan Google Sheets](https://docs.google.com/spreadsheets/d/1Udgkks__0PUg7rW0y4uVbgN8f1RMPsjH8eEwFLyvsUQ/edit?usp=sharing)**

---

> Proyek ini dibuat sebagai syarat kelulusan **Submission ETL Dicoding**. Semua hak cipta situs web yang di-scrape dipegang oleh pihak Dicoding Indonesia.
