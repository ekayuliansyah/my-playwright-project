from pages.base_page import BasePage
from data.products import SAUCE_PRODUCTS

class InventoryPage(BasePage):
    CART_ICON = ".shopping_cart_link"
    CART_BADGE = ".shopping_cart_badge"

    # --- PERBAIKAN: Berikan default value = None ---
    def add_items_to_cart(self, item_keys: list = None):
        """
        Menambahkan barang ke keranjang secara dinamis.
        Jika di panggil kosongan (), otomatis membeli backpack dan bike_light.
        """
        # Jika tidak ada list yang dimasukkan, gunakan produk default ini
        if item_keys is None:
            item_keys = ["backpack", "bike_light"]
            
        for key in item_keys:
            if key in SAUCE_PRODUCTS:
                selector = SAUCE_PRODUCTS[key]["add_id"]
                self.click(selector)
            else:
                raise ValueError(f"Produk dengan key '{key}' tidak ditemukan di data/products.py")

    def get_cart_badge_count(self):
        badge = self.page.locator(self.CART_BADGE)
        if badge.is_visible():
            return badge.text_content()
        return "0"

    def go_to_cart(self):
        self.click(self.CART_ICON)