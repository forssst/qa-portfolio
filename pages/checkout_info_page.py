from playwright.sync_api import Page


class CheckoutInfoPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name_input = page.get_by_test_id("firstName")
        self.last_name_input = page.get_by_test_id("lastName")
        self.postal_code_input = page.get_by_test_id("postalCode")
        self.continue_checkout_button = page.get_by_test_id("continue")
        self.error_box = page.get_by_test_id("error")

    def insert_values(self, firstname: str, lastname: str, postalcode: str):
        self.first_name_input.fill(firstname)
        self.last_name_input.fill(lastname)
        self.postal_code_input.fill(postalcode)

    def continue_checkout(self):
        self.continue_checkout_button.click()
