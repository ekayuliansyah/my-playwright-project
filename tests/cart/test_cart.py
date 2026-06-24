# tests/cart/test_cart.py
import pytest
from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from data.products import SAUCE_PRODUCTS

def test_cart_manipulation_add_and_remove(logged_in_page):
    # 1. Tambah 2 Barang di Halaman Depan
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_items_to_cart()
    inventory_page.go_to_cart()
    
    # 2. Validasi Awal di Halaman Keranjang
    cart_page = CartPage(logged_in_page)
    expect(cart_page.get_item_locator(SAUCE_PRODUCTS["backpack"]["name"])).to_be_visible()
    expect(cart_page.get_item_locator(SAUCE_PRODUCTS["bike_light"]["name"])).to_be_visible()
    
    # 3. Hapus 1 Barang (Bike Light)
    cart_page.remove_item(SAUCE_PRODUCTS["bike_light"]["remove_id"])
    
    # 4. Validasi Pasca Manipulasi
    assert cart_page.get_cart_badge_count() == "1", "Badge harusnya berkurang menjadi 1 setelah dihapus."
    expect(cart_page.get_item_locator(SAUCE_PRODUCTS["bike_light"]["name"])).to_be_hidden()
    expect(cart_page.get_item_locator(SAUCE_PRODUCTS["backpack"]["name"])).to_be_visible()


def test_cancel_from_cart_should_return_to_inventory(logged_in_page):
    # 1. Tambah barang & Masuk ke Keranjang
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_items_to_cart()
    inventory_page.go_to_cart()
    
    # 2. Klik Continue Shopping
    cart_page = CartPage(logged_in_page)
    cart_page.continue_shopping()
    
    # 3. Validasi: Harus kembali ke halaman Inventory utama
    logged_in_page.wait_for_url("**/inventory.html")