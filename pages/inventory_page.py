from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.products_section_title = page.get_by_test_id("title")
        self.burger_menu = page.get_by_role("button", name="Open Menu")
        self.logout_sidebar_link = page.get_by_test_id("logout-sidebar-link")

    def logout(self):
        self.burger_menu.click()
        self.logout_sidebar_link.click()
