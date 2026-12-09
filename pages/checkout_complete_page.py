from playwright.sync_api import Page


class CheckoutCompletePage:
    def __init__(self, page: Page):
        self.page = page
        self.checkout_complete_container = page.get_by_test_id(
            "checkout-complete-container"
        )
        self.complete_header = page.get_by_test_id("complete-header")
