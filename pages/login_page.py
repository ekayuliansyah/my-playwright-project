from pages.base_page import BasePage

class LoginPage(BasePage):
    # 1. Class Variables (Ditulis langsung di dalam class, TANPA 'self.')
    USERNAME = "#user-name"
    PASSWORD = "#password"
    LOGIN_BTN = "#login-button"
    ERROR_CONTAINER = "[data-test='error']"  # <-- PERBAIKAN: Hapus 'self.' di sini

    def login(self, username, password):
        # Di dalam fungsi, kita gunakan self. untuk mengakses variabel di atas
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def get_error_message(self):
        # Di dalam fungsi, kita panggil menggunakan self.ERROR_CONTAINER
        return self.page.locator(self.ERROR_CONTAINER)