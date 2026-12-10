from playwright.sync_api import Page


class CheckoutOverviewPage:
    def __init__(self, page: Page):
        self.page = page
        self.finish_checkout_button = page.get_by_test_id("finish")
        self.cart_list = page.get_by_test_id("cart-list")
        self.inventory_item_name = self.cart_list.get_by_test_id("inventory-item-name")

    def get_product_name(self, product_name: str):
        product = self.inventory_item_name.filter(has_text=product_name)
        return product

    def finish_checkout(self):
        self.finish_checkout_button.click()
