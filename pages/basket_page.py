from .base_page import BasePage
from .locators import BasketLocators


class BasketPage(BasePage):
    def should_be_empty(self):
        content = self.visible(BasketLocators.CONTENT).text
        assert not self.browser.find_elements(*BasketLocators.ITEMS), "Basket contains product rows"
        assert "basket is empty" in content.lower(), f"Empty basket message is missing: {content!r}"
