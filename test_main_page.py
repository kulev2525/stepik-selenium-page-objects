from pages.login_page import LoginPage
from pages.main_page import MainPage


HOME = "https://selenium1py.pythonanywhere.com/"


def test_guest_should_see_login_link(browser):
    home = MainPage(browser, HOME)
    home.open()
    home.should_have_login_link()


def test_guest_can_go_to_login_page(browser):
    home = MainPage(browser, HOME)
    home.open()
    home.go_to_login_page()
    LoginPage(browser, browser.current_url).should_be_login_page()
