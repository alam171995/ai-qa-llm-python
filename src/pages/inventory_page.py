from playwright.sync_api import Page

from src.pages.base_page import BasePage


class InventoryPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.products_title = page.get_by_text("Products", exact=True)
