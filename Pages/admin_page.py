from playwright.sync_api import Page


class AdminPage:

    def __init__(self, page: Page):
        self.page = page

    def open_admin_module(self):
        self.page.click("text=Admin")

    def click_add_user(self):
        self.page.click("button:has-text('Add')")

    def add_user(self):
        self.click_add_user()

        self.page.wait_for_timeout(2000)

        self.page.locator("(//div[contains(@class,'oxd-select-text')])[1]").click()
        self.page.click("text=ESS")

        self.page.locator("(//div[contains(@class,'oxd-select-text')])[2]").click()

        self.page.wait_for_timeout(5000)
        
        self.page.fill("input[placeholder='Type for hints...']", "a")

        self.page.wait_for_timeout(3000)

        self.page.keyboard.press("ArrowDown")
        self.page.keyboard.press("Enter")

        self.page.locator("input[class*='oxd-input']").nth(1).fill("khushiqa2026")

        self.page.locator("input[type='password']").nth(0).fill("Khushi@12345")
        self.page.locator("input[type='password']").nth(1).fill("Khushi@12345")

        self.page.click("button:has-text('Save')")