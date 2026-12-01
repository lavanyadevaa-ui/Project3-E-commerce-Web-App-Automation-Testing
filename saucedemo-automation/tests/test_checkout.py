from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_checkout(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    products = ProductsPage(driver)

    products.select_random_products(4)

    products.wait_for_cart_count(4)

    products.open_cart()
    
    cart = CartPage(driver)

    cart.click_checkout()

    checkout = CheckoutPage(driver)

    checkout.enter_details(
        "John",
        "Doe",
        "600001"
    )

    checkout.finish_order()

    assert (
        "Thank you for your order!"
        in checkout.get_confirmation()
    )