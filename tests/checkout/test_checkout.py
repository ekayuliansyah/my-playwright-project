# tests/checkout/test_checkout.py
import pytest
from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from data.products import SAUCE_PRODUCTS

def test_checkout_flow_with_price_assertion(logged_in_page):
    # 1. Tentukan barang apa saja yang mau dibeli secara dinamis di sini
    items_to_buy = ["backpack", "bike_light", "bolt_tshirt"]
    expected_badge_count = str(len(items_to_buy))

    # 2. Tambah Barang ke Keranjang Belanja secara Dinamis
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_items_to_cart(items_to_buy)

    assert inventory_page.get_cart_badge_count() == expected_badge_count, f"Cart badge count should be {expected_badge_count}"
    inventory_page.go_to_cart()

    # 3. Masuk Ke Halaman Keranjang & Klik Checkout
    cart_page = CartPage(logged_in_page)
    cart_page.proceed_to_checkout()

    # 4. Isi Form Informasi Pengiriman
    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.fill_information("Alipp", "Jhon", "12345")

    # 5. Ambil data riil dari halaman web
    subtotal = checkout_page.get_subtotal_price()
    tax = checkout_page.get_tax_price()
    total = checkout_page.get_total_price()

    # 6. VALIDASI NOMINAL DINAMIS
    expected_subtotal = round(sum(SAUCE_PRODUCTS[item]["price"] for item in items_to_buy), 2)
    assert subtotal == expected_subtotal, f"Expected subtotal to be {expected_subtotal}, but got {subtotal}."

    expected_total = round(subtotal + tax, 2)
    assert total == expected_total, f"Kalkulasi total salah! Sistem hitung {total}, hitungan manual {expected_total}"

    # 7. Selesaikan Pembelian & Validasi Akhir
    checkout_page.click_finish()
    expect(checkout_page.get_success_message()).to_have_text("Thank you for your order!")


@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        ("", "Jhon", "12345", "Error: First Name is required"),
        ("Alipp", "", "12345", "Error: Last Name is required"),
        ("Alipp", "Jhon", "", "Error: Postal Code is required"),
    ]
)
def test_checkout_validation_errors(logged_in_page, first_name, last_name, postal_code, expected_error):
    # 1. Masuk ke Halaman Checkout
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_items_to_cart()
    inventory_page.go_to_cart()
    
    cart_page = CartPage(logged_in_page)
    cart_page.proceed_to_checkout()
    
    # 2. Isi data yang salah / kosong sesuai parameter
    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.fill_information(first_name, last_name, postal_code)
    
    # 3. Validasi munculnya pesan error yang sesuai
    expect(checkout_page.get_error_message()).to_have_text(expected_error)


def test_cancel_from_checkout_information_should_return_to_cart(logged_in_page):
    # 1. Jalan sampai halaman isi informasi
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_items_to_cart()
    inventory_page.go_to_cart()
    CartPage(logged_in_page).proceed_to_checkout()
    
    # 2. Klik Cancel di halaman Form Informasi
    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.click_cancel()
    
    # 3. Validasi: Harus mundur ke halaman Cart (keranjang)
    logged_in_page.wait_for_url("**/cart.html")


def test_cancel_from_checkout_overview_should_return_to_inventory(logged_in_page):
    # 1. Isi Form Informasi hingga masuk ke halaman hitung harga (Overview)
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_items_to_cart()
    inventory_page.go_to_cart()
    CartPage(logged_in_page).proceed_to_checkout()
    
    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.fill_information("Alipp", "Jhon", "12345")
    logged_in_page.wait_for_url("**/checkout-step-two.html")
    
    # 2. Klik Cancel di halaman Overview sebelum klik Finish
    checkout_page.click_cancel()
    
    # 3. Validasi: Mengembalikan kita ke halaman Inventory utama
    logged_in_page.wait_for_url("**/inventory.html")