# Selenium and Python course exercises

These tests cover the course's Oscar Sandbox storefront. They exercise login, registration, product pages, the basket, and the localized add-to-basket button.

Use Python 3.11 or later and Google Chrome. Selenium Manager obtains a compatible ChromeDriver on the first run.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest --language=es test_items.py
.\.venv\Scripts\python.exe -m pytest -v --tb=line --language=en -m need_review
```

By default the tests use British English and run Chrome headlessly. Pass `--headed` to see the browser and `--language=fr` to check French. The authenticated test creates a fresh synthetic account on the training sandbox.

`registration_smoke.py` is the earlier selective-locator exercise. Its first URL should pass. The second fixture deliberately omits the last-name field, so the script should raise `NoSuchElementException` on that page.
