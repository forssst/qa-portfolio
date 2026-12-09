from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_list = page.get_by_test_id("cart-list")
        self.inventory_item = self.cart_list.get_by_test_id("inventory-item")
        self.inventory_item_name = self.cart_list.get_by_test_id("inventory-item-name")
        self.checkout_button = page.get_by_test_id("checkout")

    def open(self):
        self.page.goto("/cart.html")

    def get_product_name(self, product_name: str):
        product = self.inventory_item_name.filter(has_text=product_name)
        return product

    def remove_product(self, product_name: str):
        product = self.inventory_item.filter(has_text=product_name)
        product.get_by_role("button", name="Remove").click()

    def go_to_checkout(self):
        self.checkout_button.click()
