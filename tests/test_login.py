import re

import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_login_succeeds_with_standard_user_credentials(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    login_page.open()

    login_page.login(username="standard_user", password="secret_sauce")

    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(inventory_page.products_section_title).to_have_text("Products")


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        (
            "standard_user",
            "wrongpassword",
            "Epic sadface: Username and password do not match any user in this service",
        ),
        ("", "secret_sauce", "Epic sadface: Username is required"),
        ("standard_user", "", "Epic sadface: Password is required"),
        (
            "locked_out_user",
            "secret_sauce",
            "Epic sadface: Sorry, this user has been locked out.",
        ),
    ],
    ids=["wrong_password", "empty_username", "empty_password", "locked_out_user"],
)
def test_login_fails_with_invalid_credentials(
    page: Page, username, password, expected_error
):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login(username=username, password=password)

    expect(page).not_to_have_url(re.compile(r"/inventory\.html$"))
    expect(login_page.error_message).to_have_text(expected_error)


def test_logout_returns_user_to_login_page(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    login_page.open()
    login_page.login(username="standard_user", password="secret_sauce")

    inventory_page.logout()

    expect(page).to_have_url("/")
    expect(login_page.username_input).to_be_visible()
