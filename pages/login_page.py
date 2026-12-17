from urllib.parse import urlparse

from .base_page import BasePage
from .locators import LoginLocators


class LoginPage(BasePage):
    def should_be_login_page(self):
        path = urlparse(self.browser.current_url).path
        assert path.endswith("/accounts/login/"), f"Unexpected login page URL: {path}"
        assert self.visible(LoginLocators.LOGIN_FORM).is_displayed()
        assert self.visible(LoginLocators.REGISTER_FORM).is_displayed()

    def register_new_user(self, email, password):
        self.visible(LoginLocators.EMAIL).send_keys(email)
        self.visible(LoginLocators.PASSWORD).send_keys(password)
        self.visible(LoginLocators.PASSWORD_AGAIN).send_keys(password)
        self.click(LoginLocators.SUBMIT_REGISTRATION)
