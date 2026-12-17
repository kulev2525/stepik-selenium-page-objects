import sys

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def check_registration(browser, url):
    browser.get(url)
    browser.find_element(By.CSS_SELECTOR, ".first_block input.first").send_keys("Ivan")
    browser.find_element(By.CSS_SELECTOR, ".first_block input.second").send_keys("Petrov")
    browser.find_element(By.CSS_SELECTOR, ".first_block input.third").send_keys("demo@example.com")
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()
    confirmation = WebDriverWait(browser, 5).until(EC.visibility_of_element_located((By.TAG_NAME, "h1")))
    expected = "Congratulations! You have successfully registered!"
    assert confirmation.text == expected, f"Unexpected confirmation: {confirmation.text!r}"


if __name__ == "__main__":
    default_url = "https://suninjuly.github.io/registration1.html"
    with webdriver.Chrome() as driver:
        check_registration(driver, sys.argv[1] if len(sys.argv) > 1 else default_url)
