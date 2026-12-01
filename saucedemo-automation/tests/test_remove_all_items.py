from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


def test_remove_all_items(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    products = ProductsPage(driver)

    products.select_random_products(4)

    products.wait_for_cart_count(4)

    products.open_cart()

    cart = CartPage(driver)

    cart.remove_all_items()

    cart.wait_until_cart_empty()

    assert cart.is_cart_empty()