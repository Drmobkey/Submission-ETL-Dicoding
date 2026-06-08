import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
import requests
from utils.extract import scrape_main

class TestExtract(unittest.TestCase):
    @patch('utils.extract.requests.get')
    def test_scrape_main_success(self, mock_get):
        # Membuat HTML tiruan
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = '''
        <div class="collection-card">
            <h3 class="product-title">T-shirt Mock</h3>
            <span class="price">$15.00</span>
            <p>Rating: ⭐ 4.5 / 5</p>
            <p>2 Colors</p>
            <p>Size: L</p>
            <p>Gender: Men</p>
        </div>
        '''
        mock_get.return_value = mock_response

        # Kita biarkan looping berjalan normal (50x) karena sudah dipalsukan dan sangat cepat
        df = scrape_main()

        # Memastikan output bukan dataframe kosong dan datanya sesuai
        self.assertFalse(df.empty)
        self.assertEqual(df.iloc[0]['Title'], 'T-shirt Mock')
        self.assertIn('timestamp', df.columns)

    @patch('utils.extract.requests.get')
    def test_scrape_main_error(self, mock_get):
        # Gunakan spesifik RequestException dari library requests
        mock_get.side_effect = requests.exceptions.RequestException("Network Timeout")
        
        df = scrape_main()
            
        # Jika error, fungsi extract kita diatur untuk mengembalikan dataframe kosong
        self.assertTrue(df.empty)

if __name__ == '__main__':
    unittest.main()