from pages.base_page import BasePage

class DashboardPage(BasePage):
    # Lokator untuk tombol menu tiga garis dan link logout
    BURGER_MENU_BTN = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"

    def logout(self):
        # Alur: Klik menu samping -> Klik tulisan Logout
        self.click(self.BURGER_MENU_BTN)
        self.click(self.LOGOUT_LINK)