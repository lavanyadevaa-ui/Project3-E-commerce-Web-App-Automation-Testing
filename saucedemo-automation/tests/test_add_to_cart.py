from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_add_to_cart(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    products = ProductsPage(driver)

    products.select_random_products(4)

    products.wait_for_cart_count(4)

    assert (
        products.get_cart_count()
        == "4"
    )