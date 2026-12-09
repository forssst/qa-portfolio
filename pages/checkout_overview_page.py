from playwright.sync_api import Page


class CheckoutOverviewPage:
    def __init__(self, page: Page):
        self.page = page
        self.finish_checkout_button = page.get_by_test_id("finish")

    def finish_checkout(self):
        self.finish_checkout_button.click()
