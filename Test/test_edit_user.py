from playwright.sync_api import sync_playwright
from Pages.login_page import LoginPage
from Pages.admin_page import AdminPage


def test_edit_user():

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

        # Search user
        page.fill("(//input[contains(@class,'oxd-input')])[2]", "khushiqa2026")

        page.click("button:has-text('Search')")

        page.wait_for_timeout(3000)

        # Click Edit button
        page.locator("button i.bi-pencil-fill").first.click()

        page.wait_for_timeout(3000)

        # Open Status dropdown
       # page.locator("(//div[contains(@class,'oxd-select-text')])[2]").click()

       # page.wait_for_timeout(2000)

        # Select Disabled
        #page.click("text=Disabled")

        page.click("button:has-text('Save')")

        page.wait_for_timeout(5000)

        browser.close()