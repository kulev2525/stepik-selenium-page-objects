from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .locators import SharedLocators


class BasePage:
    def __init__(self, browser, url):
        self.browser = browser
        self.url = url
        self.wait = WebDriverWait(browser, 10)

    def open(self):
        self.browser.get(self.url)

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def should_have_login_link(self):
        assert self.visible(SharedLocators.LOGIN).is_displayed()

    def go_to_login_page(self):
        self.click(SharedLocators.LOGIN)

    def go_to_basket_page(self):
        self.click(SharedLocators.BASKET)

    def should_be_authorized(self):
        assert self.visible(SharedLocators.USER).is_displayed()
