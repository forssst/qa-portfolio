import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_adding_product_updates_cart_badge(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    login_page.open()

    login_page.login(username="standard_user", password="secret_sauce")

    inventory_page.add_to_cart("Sauce Labs Backpack")

    expect(inventory_page.shopping_cart_badge).to_have_text("1")


def test_added_product_is_displayed_in_cart(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    login_page.open()

    login_page.login(username="standard_user", password="secret_sauce")

    inventory_page.add_to_cart("Sauce Labs Backpack")

    inventory_page.go_to_cart()

    expect(page).to_have_url("/cart.html")

    product = cart_page.check_product_in_cart("Sauce Labs Backpack")

    expect(cart_page.inventory_item).to_be_visible()
    expect(product).to_have_text("Sauce Labs Backpack")
