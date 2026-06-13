from playwright.sync_api import sync_playwright
from Pages.login_page import LoginPage
from Pages.admin_page import AdminPage


def test_add_user():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        login = LoginPage(page)
        admin = AdminPage(page)

        login.navigate()
        login.login("Admin", "admin123")

        page.wait_for_timeout(3000)

        admin.open_admin_module()

        page.wait_for_timeout(3000)

        admin.add_user()

        page.wait_for_timeout(5000)

        assert "admin" in page.url.lower()

        browser.close()