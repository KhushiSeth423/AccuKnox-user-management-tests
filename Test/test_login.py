from playwright.sync_api import sync_playwright
from Pages.login_page import LoginPage

def test_login():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        login = LoginPage(page)

        login.navigate()
        login.login("Admin", "admin123")

        page.wait_for_timeout(3000)

        assert "dashboard" in page.url.lower()

        browser.close()