from typing import Mapping

from playwright.sync_api import Page

from src.pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username_input = page.get_by_role("textbox", name="Username")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Login")

    def goto(self) -> None:
        self.page.goto("https://www.saucedemo.com")

    def login_as(self, credentials: Mapping[str, str]) -> None:
        self.username_input.fill(credentials["username"])
        self.password_input.fill(credentials["password"])
        self.login_button.click()
