from selenium.webdriver.common.by import By

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.menu_page import MenuPage


def test_reset_app_state(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    products = ProductsPage(driver)

    products.select_random_products(4)

    products.wait_for_cart_count(4)

    menu = MenuPage(driver)

    menu.reset_app_state()

    products.wait.until(
        lambda d:
        len(
            d.find_elements(
                By.CLASS_NAME,
                "shopping_cart_badge"
            )
        ) == 0
    )

    badges = driver.find_elements(
        By.CLASS_NAME,
        "shopping_cart_badge"
    )

    assert len(badges) == 0