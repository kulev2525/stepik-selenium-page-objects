from selenium.webdriver.common.by import By


class SharedLocators:
    LOGIN = (By.ID, "login_link")
    BASKET = (By.CSS_SELECTOR, ".basket-mini a[href*='/basket/']")
    USER = (By.CSS_SELECTOR, "#top_page a[href$='/accounts/']")


class LoginLocators:
    LOGIN_FORM = (By.ID, "login_form")
    REGISTER_FORM = (By.ID, "register_form")
    EMAIL = (By.ID, "id_registration-email")
    PASSWORD = (By.ID, "id_registration-password1")
    PASSWORD_AGAIN = (By.ID, "id_registration-password2")
    SUBMIT_REGISTRATION = (By.NAME, "registration_submit")


class ProductLocators:
    ADD = (By.CSS_SELECTOR, "#add_to_basket_form button.btn-add-to-basket")
    TITLE = (By.CSS_SELECTOR, ".product_main h1")
    PRICE = (By.CSS_SELECTOR, ".product_main .price_color")
    ADDED_TITLE = (By.CSS_SELECTOR, "#messages .alert-success strong")
    BASKET_TOTAL = (By.CSS_SELECTOR, "#messages .alert-info strong")


class BasketLocators:
    ITEMS = (By.CSS_SELECTOR, ".basket-items")
    CONTENT = (By.ID, "content_inner")
