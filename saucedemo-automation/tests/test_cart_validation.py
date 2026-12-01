from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


def test_cart_validation(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    products = ProductsPage(driver)

    selected = products.select_random_products(4)

    products.wait_for_cart_count(4)

    products.open_cart()

    cart = CartPage(driver)

    cart_items = cart.get_cart_items()

    selected_names = [
        p["name"]
        for p in selected
    ]

    cart_names = [
        c["name"]
        for c in cart_items
    ]

    assert (
        set(selected_names)
        == set(cart_names)
    )