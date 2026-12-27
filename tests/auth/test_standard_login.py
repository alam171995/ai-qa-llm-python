import re

import pytest
from playwright.sync_api import expect

from src.pages.inventory_page import InventoryPage
from src.pages.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.critical
def test_standard_user_reaches_inventory(page, users):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.goto()
    login_page.login_as(users["standard"])

    expect(inventory_page.products_title).to_be_visible()
    expect(page).to_have_url(re.compile(r".*/inventory\.html$"))
