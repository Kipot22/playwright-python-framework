from playwright.sync_api import Page, expect


def test_successful_login(page: Page):
    page.goto("/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url("/inventory.html")
    expect(page.locator(".title")).to_have_text("Products")