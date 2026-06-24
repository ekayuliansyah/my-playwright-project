# data/products.py
import json
import os

# Cari lokasi file JSON secara aman menggunakan absolute path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(BASE_DIR, "test_data", "products.json")

# Baca file JSON dan masukkan ke dalam variabel SAUCE_PRODUCTS
with open(JSON_PATH, "r") as file:
    SAUCE_PRODUCTS = json.load(file)