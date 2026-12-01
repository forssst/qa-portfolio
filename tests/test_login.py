import re

from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_login_succeeds_with_standard_user_credentials(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    login_page.open()
    login_page.login(username="standard_user", password="secret_sauce")
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(inventory_page.products_section_title).to_have_text("Products")
    