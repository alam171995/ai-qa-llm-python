from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def goto(self) -> None:
        raise NotImplementedError("goto() must be implemented by the child page class")

    def wait_for_ready(self) -> None:
        self.page.wait_for_load_state("domcontentloaded")
