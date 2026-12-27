import pytest
from playwright.sync_api import Page

from src.pages.inventory_page import InventoryPage
from src.pages.login_page import LoginPage


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    return InventoryPage(page)
