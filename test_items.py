from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.locators import ProductLocators


PRODUCT = "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"


def test_product_page_has_add_to_basket_button(browser):
    browser.get(PRODUCT)
    button = WebDriverWait(browser, 10).until(EC.visibility_of_element_located(ProductLocators.ADD))
    assert button.is_enabled(), "Add-to-basket button is disabled"
