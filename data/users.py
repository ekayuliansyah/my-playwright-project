# data/users.py
import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(BASE_DIR, "test_data", "users.json")

with open(JSON_PATH, "r") as file:
    _user_data = json.load(file)

# Ambil data dari JSON, tapi tetap prioritaskan .env jika ada (Gaya Senior QA)
STANDARD_USER = {
    "username": os.getenv("SD_USERNAME", _user_data["standard_user"]["username"]),
    "password": os.getenv("SD_PASSWORD", _user_data["standard_user"]["password"])
}

LOCKED_OUT_USER = _user_data["locked_out_user"]