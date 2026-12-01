
from playwright.sync_api import Page, expect


def test_homepage_has_correct_title(page: Page):
    page.goto('/')
    expect(page).to_have_title('Swag Labs')