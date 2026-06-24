# tests/auth/test_login.py
import pytest
from playwright.sync_api import expect 
from pages.login_page import LoginPage
from data.users import STANDARD_USER, LOCKED_OUT_USER  # <-- Pusat data terpusat kita

# --- APPROACH 1: Fungsi Terpisah (Karena Flow & Hasil Akhir Berbeda) ---

def test_login_success(page, base_url):
    page.goto(base_url)
    login_page = LoginPage(page)
    
    # Ambil data standard_user yang aman dari risiko .env kosong
    login_page.login(STANDARD_USER["username"], STANDARD_USER["password"])
    page.wait_for_url("**/inventory.html")
    assert "inventory" in page.url

def test_login_locked_out_user(page, base_url):
    page.goto(base_url)
    login_page = LoginPage(page)
    
    # Ambil data locked_out_user langsung dari JSON secara konsisten
    login_page.login(LOCKED_OUT_USER["username"], LOCKED_OUT_USER["password"])
    expect(login_page.get_error_message()).to_contain_text("Epic sadface: Sorry, this user has been locked out.")


# --- APPROACH 2: Dijadikan Satu (Karena Flow Sama, Cuma Beda Data) ---

@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("", "secret_sauce", "Epic sadface: Username is required"),
        ("standard_user", "", "Epic sadface: Password is required"),
        ("user_palsu", "password_palsu", "Epic sadface: Username and password do not match any user in this service"),
    ]
)
def test_login_validation_errors(page, base_url, username, password, expected_error):
    page.goto(base_url)
    login_page = LoginPage(page)
    login_page.login(username, password)
    
    # Semua data di atas akan divalidasi oleh 1 baris kode yang sama ini:
    expect(login_page.get_error_message()).to_contain_text(expected_error)