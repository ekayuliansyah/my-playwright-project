# tests/conftest.py
import pytest
import base64  # <-- Ditambahkan untuk kebutuhan encoding screenshot ke HTML
from pages.login_page import LoginPage
from data.users import STANDARD_USER

@pytest.fixture
def logged_in_page(page, base_url):
    """
    Fixture untuk menyediakan object 'page' yang sudah otomatis dalam kondisi login.
    Aman dan mendukung fallback JSON jika .env kosong.
    """
    # Pertahanan berlapis jika base_url bernilai None saat parallel running (-n auto)
    url_tujuan = base_url if base_url else "https://www.saucedemo.com/"
    
    page.goto(url_tujuan)
    login_page = LoginPage(page)
    
    # Gunakan data dari STANDARD_USER yang sudah cerdas memilih .env atau JSON
    login_page.login(STANDARD_USER["username"], STANDARD_USER["password"])
    page.wait_for_url("**/inventory.html")
    
    yield page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook bawaan Pytest untuk memantau status pengujian.
    Jika tes FAILED, otomatis mengambil screenshot dari Playwright 
    dan menyisipkannya langsung ke dalam file laporan pytest-html.
    """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' or report.when == 'setup':
        xfail = hasattr(report, 'wasxfail')
        
        # Cek jika tes gagal (FAILED)
        if (report.failed and not xfail) or (report.skipped and xfail):
            page = None
            if 'page' in item.funcargs:
                page = item.funcargs['page']
            elif 'logged_in_page' in item.funcargs:
                page = item.funcargs['logged_in_page']

            if page:
                screenshot_bytes = page.screenshot(type="png")
                screenshot_base64 = base64.b64encode(screenshot_bytes).decode('utf-8')
                
                # Element HTML untuk menampilkan gambar di report
                html_img = (
                    f'<div style="margin-top: 10px;">'
                    f'<p><b>📸 Screenshot Terakhir Saat Eror:</b></p>'
                    f'<img src="data:image/png;base64,{screenshot_base64}" alt="screenshot" '
                    f'style="width:500px; border:2px solid #ff4d4d; border-radius:4px; cursor:pointer;" '
                    f'onclick="window.open(this.src)"/>'
                    f'</div>'
                )
                extra.append(pytest_html.extras.html(html_img))
                
        report.extra = extra