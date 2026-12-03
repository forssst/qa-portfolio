from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_quantity = page.get_by_test_id("item-quantity")
