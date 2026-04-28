import time

from playwright.sync_api import Page


class BasePage:

    def __init__(self, page: Page):
        self.page: Page = page

    def fill_text(self, locator, text):
        # write to logging
        time.sleep(0.4)
        self.page.locator(locator).highlight()
        self.page.locator(locator).fill(text)

    def click(self, locator):
        # write to logging
        time.sleep(1)
        self.page.locator(locator).click()

    def get_text(self, locator):
        return self.page.locator(locator).inner_text()