import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.checkout_complete_page import CheckoutCompletePage
from pages.checkout_info_page import CheckoutInfoPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        ("", "Kowalski", "65-001", "Error: First Name is required"),
        ("Jan", "", "65-001", "Error: Last Name is required"),
        ("Jan", "Kowalski", "", "Error: Postal Code is required"),
    ],
    ids=["empty first name", "empty last name", "empty postal code"],
)
def test_checkout_fails_with_missing_data(
    page: Page,
    checkout_info_page,
    first_name,
    last_name,
    postal_code,
    expected_error,
):
    checkout_info_page.insert_values(first_name, last_name, postal_code)
    checkout_info_page.continue_checkout()

    expect(checkout_info_page.error_box).to_have_text(expected_error)
    expect(page).to_have_url("/checkout-step-one.html")


def test_user_can_complete_checkout(page: Page, checkout_info_page, product_name):
    checkout_overview_page = CheckoutOverviewPage(page)
    checkout_complete_page = CheckoutCompletePage(page)
    first_name = "John"
    last_name = "Doe"
    postal_code = "65-001"

    checkout_info_page.insert_values(first_name, last_name, postal_code)
    checkout_info_page.continue_checkout()

    expect(page).to_have_url("/checkout-step-two.html")

    product = checkout_overview_page.get_product_name(product_name)
    expect(product).to_be_visible()

    checkout_overview_page.finish_checkout()
    expect(page).to_have_url("/checkout-complete.html")
    expect(checkout_complete_page.complete_header).to_have_text(
        "Thank you for your order!"
    )
