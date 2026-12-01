from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_product_selection(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    products = ProductsPage(driver)

    selected = products.select_random_products(
        4
    )

    assert len(selected) == 4