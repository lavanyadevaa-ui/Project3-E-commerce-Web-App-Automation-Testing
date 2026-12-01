from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_cart_visibility(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    products = ProductsPage(driver)

    assert products.is_element_displayed(
        products.CART_LINK
    )