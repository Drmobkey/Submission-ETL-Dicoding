import unittest
import pandas as pd
from utils.transform import transform_data

class TestTransform(unittest.TestCase):
    def test_transform_data_valid(self):
        # Membuat data mentah yang kotor
        raw_data = {
            'Title': ['T-shirt 1', 'Unknown Product'],
            'Price': ['$100.00', 'Price Unavailable'],
            'Rating': ['Rating: ⭐ 4.5 / 5', 'Rating: ⭐ Invalid Rating / 5'],
            'Colors': ['3 Colors', '2 Colors'],
            'Size': ['Size: M', 'Size: L'],
            'Gender': ['Gender: Men', 'Gender: Women']
        }
        df_raw = pd.DataFrame(raw_data)
        
        # Eksekusi fungsi transform
        df_clean = transform_data(df_raw)

        # Memastikan baris "Unknown Product" terhapus sehingga sisa 1 baris
        self.assertEqual(len(df_clean), 1)
        
        # Memastikan konversi kurs $100 * 16000 berhasil menjadi integer
        self.assertEqual(df_clean.iloc[0]['Price'], 1600000)
        self.assertEqual(df_clean.iloc[0]['Rating'], 4.5)
        self.assertEqual(df_clean.iloc[0]['Colors'], 3)
        self.assertEqual(df_clean.iloc[0]['Size'], 'M')
        self.assertEqual(df_clean.iloc[0]['Gender'], 'Men')

    def test_transform_empty_data(self):
        # Menyimulasikan apa yang terjadi jika data yang masuk kosong
        df_clean = transform_data(pd.DataFrame())
        self.assertTrue(df_clean.empty)

if __name__ == '__main__':
    unittest.main()