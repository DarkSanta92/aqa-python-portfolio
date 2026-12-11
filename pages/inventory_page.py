import allure
from playwright.sync_api import Page
from pages.base_page import BasePage

class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.header_title = page.locator(".title")
        self.add_backpack_button = page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')
        self.cart_badge = page.locator(".shopping_cart_badge")

    @allure.step("Получить заголовок главной")
    def get_title_text(self) -> str:
        return self.header_title.inner_text()
    
    @allure.step("Добавить товар в корзину")
    def add_backpack_to_cart(self):
        self.add_backpack_button.click()

    @allure.step("Получить количество товара в корзине")
    def get_cart_count(self) -> str:
        return self.cart_badge.inner_text()
