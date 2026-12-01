from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


def test_remove_from_cart(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    products = ProductsPage(driver)

    products.select_random_products(4)

    products.wait_for_cart_count(4)

    products.open_cart()

    cart = CartPage(driver)

    assert cart.get_cart_count() == 4

    cart.remove_first_item()

    assert cart.get_cart_count() == 3