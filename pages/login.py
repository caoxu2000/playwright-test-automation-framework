from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.locator('#user-name')
        self.password = page.locator('#password')
        self.submit = page.locator('#login-button')
        self.error = page.locator('[data-test="error"]')

    def open(self):
        self.page.goto('/')

    def login(self, username: str, password: str):
        self.username.fill(username)
        self.password.fill(password)
        self.submit.click()
