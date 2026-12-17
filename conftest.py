import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--language", default="en", help="Browser content language")
    parser.addoption("--headed", action="store_true", help="Show the Chrome window")


@pytest.fixture
def browser(request):
    language = request.config.getoption("--language")
    options = webdriver.ChromeOptions()
    options.add_experimental_option("prefs", {"intl.accept_languages": language})
    options.add_argument("--window-size=1280,900")
    if not request.config.getoption("--headed"):
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)
    try:
        yield driver
    finally:
        driver.quit()
