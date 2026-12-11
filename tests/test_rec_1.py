import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    # page.goto("chrome-error://chromewebdata/")
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login", wait_until="domcontentloaded")
    page.get_by_role("heading", name="Login").click()
    page.get_by_text("LoginUsername : AdminPassword").click()
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Username").press("Tab")
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("navigation", name="Sidepanel").get_by_role("button").click()
    page.get_by_role("listitem").filter(has_text="John Doe").locator("i").click()
    page.get_by_role("menuitem", name="Logout").click()
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="Login").click()
    page.locator("div").nth(2).click()
    expect(page.get_by_role("textbox", name="Username")).to_be_visible()
    expect(page.get_by_role("img", name="company-branding")).to_be_visible()
    page.locator("div").nth(5).click()
    expect(page.get_by_role("textbox", name="Username")).to_be_visible()
    expect(page.locator("form")).to_contain_text("Username")