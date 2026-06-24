# tests/auth/test_logout.py
import pytest
from playwright.sync_api import expect 
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from data.users import STANDARD_USER  # <-- Hubungkan ke pusat data pintar

def test_logout_success(page, base_url):
    # Langkah 1: Login terlebih dahulu menggunakan data terpusat
    page.goto(base_url)
    login_page = LoginPage(page)
    login_page.login(STANDARD_USER["username"], STANDARD_USER["password"])
    page.wait_for_url("**/inventory.html")
    
    dashboard_page = DashboardPage(page)
    dashboard_page.logout()

    expect(page).to_have_url(base_url)