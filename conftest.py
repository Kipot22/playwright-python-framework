import pytest
from playwright.sync_api import sync_playwright
from playwright.sync_api import Playwright

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

# @pytest.fixture(scope="session", autouse=True)
# def set_test_id_attribute(playwright: Playwright):
#     playwright.selectors.set_test_id_attribute("data-test")
