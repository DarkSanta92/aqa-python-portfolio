import allure
from playwright.sync_api import Page
from pages.base_page import BasePage

class LoginPage(BasePage):
    URL = "https://saucedemo.com"

    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator('[data-test="error"]')
    @allure.step("Открыть страницу логина")
    def open_login_page(self):
        self.open(self.URL)

    @allure.step("Авторизоваться пользователем '{username}'")
    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        
    @allure.step("Получить текст ошибки авторизации")
    def get_error_text(self) -> str:
        return self.error_message.inner_text()
