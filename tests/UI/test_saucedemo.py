from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_successful_login(page: Page):
    # Arrange 
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    # Act 
    login_page.open_login_page()
    login_page.login("standard_user", "secret_sauce")

    # Assert 
    assert "inventory.html" in inventory_page.get_current_url()
    assert inventory_page.get_title_text() == "Products"


def test_locked_out_user_shows_error(page: Page):
    # Arrange
    login_page = LoginPage(page)

    # Act (Пробуем войти под заблокированным пользователем)
    login_page.open_login_page()
    login_page.login("locked_out_user", "secret_sauce")

    # Assert 
    assert "Sorry, this user has been locked out" in login_page.get_error_text()

def test_add_backpack_to_cart(page: Page):
    # Arrange
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    # Act
    login_page.open_login_page()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_backpack_to_cart()

    # Assert
    assert inventory_page.get_cart_count() == "1"