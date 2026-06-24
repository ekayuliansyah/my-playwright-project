from pages.base_page import BasePage

class CartPage(BasePage):
    CHECKOUT_BTN = "#checkout"
    CART_BADGE = ".shopping_cart_badge"
    CONTINUE_SHOPPING_BTN = "#continue-shopping"  # <-- Tambah ini

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BTN)

    def remove_item(self, remove_selector):
        self.click(remove_selector)

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BTN)  # <-- Tambah ini

    def get_cart_badge_count(self):
        badge = self.page.locator(self.CART_BADGE)
        if badge.is_visible():
            return badge.text_content()
        return "0"

    def get_item_locator(self, item_name):
        return self.page.locator(".inventory_item_name", has_text=item_name)