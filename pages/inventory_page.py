from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.products_section_title = page.get_by_test_id("title")
        self.burger_menu = page.get_by_role("button", name="Open Menu")
        self.logout_sidebar_link = page.get_by_test_id("logout-sidebar-link")
        self.shopping_cart_link = page.get_by_test_id("shopping-cart-link")
        self.shopping_cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.inventory_item = page.get_by_test_id("inventory-item")

    def open(self):
        self.page.goto("/inventory.html")

    def logout(self):
        self.burger_menu.click()
        self.logout_sidebar_link.click()

    def add_to_cart(self, product_name: str):
        product = self.inventory_item.filter(has_text=product_name)
        product.get_by_role("button", name="Add to cart").click()

    def go_to_cart(self):
        self.shopping_cart_link.click()
