import unittest
from unittest.mock import patch
import pandas as pd
from utils.load import load_to_csv, load_to_postgres, load_to_gsheets

class TestLoad(unittest.TestCase):
    def setUp(self):
        # Siapkan dataframe dummy untuk dites
        self.df = pd.DataFrame({'Title': ['T-shirt'], 'Price': [1000]})

    @patch('pandas.DataFrame.to_csv')
    def test_load_to_csv(self, mock_to_csv):
        load_to_csv(self.df, 'test.csv')
        # Memastikan fungsi pd.to_csv dipanggil 1 kali
        mock_to_csv.assert_called_once()

    @patch('utils.load.create_engine')
    @patch('pandas.DataFrame.to_sql')
    def test_load_to_postgres(self, mock_to_sql, mock_create_engine):
        load_to_postgres(self.df, 'fake_url', 'fake_table')
        # Memastikan engine database dipanggil
        mock_create_engine.assert_called_once_with('fake_url')

    @patch('utils.load.build')
    @patch('utils.load.Credentials.from_service_account_file')
    def test_load_to_gsheets(self, mock_creds, mock_build):
        load_to_gsheets(self.df, 'fake_spreadsheet_id')
        # Memastikan kredensial API dan koneksi build dipanggil
        mock_creds.assert_called_once()
        mock_build.assert_called_once()

if __name__ == '__main__':
    unittest.main()