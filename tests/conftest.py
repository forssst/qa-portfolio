import pytest
from playwright.sync_api import Page, Playwright, expect

from pages.cart_page import CartPage
from pages.checkout_info_page import CheckoutInfoPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture(scope="session", autouse=True)
def configure_test_id(playwright: Playwright):
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def product_name():
    return "Sauce Labs Backpack"


@pytest.fixture
def checkout_info_page(page: Page, product_name) -> CheckoutInfoPage:
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)

    login_page.open()
    login_page.login(username="standard_user", password="secret_sauce")
    inventory_page.add_to_cart(product_name)
    inventory_page.go_to_cart()
    cart_page.go_to_checkout()

    expect(page).to_have_url("/checkout-step-one.html")
    return CheckoutInfoPage(page)
