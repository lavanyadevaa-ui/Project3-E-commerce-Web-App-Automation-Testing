from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_sort_low_to_high(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    products = ProductsPage(driver)

    products.sort_low_to_high()

    prices = products.get_product_prices()

    assert prices == sorted(prices)