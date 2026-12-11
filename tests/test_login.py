import re
from playwright.sync_api import Page, expect
from pages.orangehrm_home_page import HomePage
from pages.orangehrm_login_page import LoginPage


def test_example(page: Page) -> None:
    login_page = LoginPage(page)
    home_page = HomePage(page)

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    login_page.enter_username("Admin")
    login_page.enter_password("admin123")
    login_page.click_login_button()

    home_page.is_upgrade_button_visible()
    home_page.click_performance()
    home_page.click_dashboard()

def test_login_wrong_password(page: Page) -> None:
    login_page = LoginPage(page)

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    login_page.enter_username("standard_user")
    login_page.enter_password("wrong_password")
    login_page.click_login_button()
    expect(page.get_by_text("Invalid credentials")).to_be_visible()

def test_login_empty_username(page: Page) -> None:
    login_page = LoginPage(page)

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    login_page.enter_password("wrong_password")
    login_page.click_login_button()
    expect(page.get_by_text("Required")).to_be_visible()


