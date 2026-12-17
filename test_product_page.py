from uuid import uuid4

import pytest

from pages.basket_page import BasketPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from test_items import PRODUCT


class TestUserAddToBasketFromProductPage:
    @pytest.fixture(autouse=True)
    def setup(self, browser):
        login = LoginPage(browser, "https://selenium1py.pythonanywhere.com/accounts/login/")
        login.open()
        login.register_new_user(f"stepik-{uuid4().hex}@example.com", f"Sandbox-{uuid4().hex}")
        login.should_be_authorized()

    @pytest.mark.need_review
    def test_user_can_add_product_to_basket(self, browser):
        page = ProductPage(browser, PRODUCT)
        page.open()
        name, price = page.product_details()
        page.add_to_basket()
        page.should_show_product_in_basket(name, price)


@pytest.mark.need_review
def test_guest_can_add_product_to_basket(browser):
    page = ProductPage(browser, PRODUCT)
    page.open()
    name, price = page.product_details()
    page.add_to_basket()
    page.should_show_product_in_basket(name, price)


@pytest.mark.need_review
def test_guest_cant_see_product_in_basket_opened_from_product_page(browser):
    page = ProductPage(browser, PRODUCT)
    page.open()
    page.go_to_basket_page()
    BasketPage(browser, browser.current_url).should_be_empty()


@pytest.mark.need_review
def test_guest_can_go_to_login_page_from_product_page(browser):
    page = ProductPage(browser, PRODUCT)
    page.open()
    page.go_to_login_page()
    LoginPage(browser, browser.current_url).should_be_login_page()
