import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_saucedemo_login_page_loads(page):
    page.goto("https://www.saucedemo.com")

    expect(page.get_by_role("textbox", name="Username")).to_be_visible()
    expect(page.get_by_role("textbox", name="Password")).to_be_visible()
