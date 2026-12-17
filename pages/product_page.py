from .base_page import BasePage
from .locators import ProductLocators


class ProductPage(BasePage):
    def product_details(self):
        return self.visible(ProductLocators.TITLE).text, self.visible(ProductLocators.PRICE).text

    def add_to_basket(self):
        self.click(ProductLocators.ADD)

    def should_show_product_in_basket(self, expected_name, expected_price):
        added_name = self.visible(ProductLocators.ADDED_TITLE).text
        basket_total = self.visible(ProductLocators.BASKET_TOTAL).text
        assert added_name == expected_name, f"Added product: {added_name!r}, expected: {expected_name!r}"
        assert basket_total == expected_price, f"Basket total: {basket_total!r}, expected: {expected_price!r}"
