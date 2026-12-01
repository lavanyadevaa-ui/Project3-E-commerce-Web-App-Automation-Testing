from pages.login_page import LoginPage


def test_valid_login(driver):

    login = LoginPage(driver)

    login.login(
        "standard_user",
        "secret_sauce"
    )

    login.wait_for_url_contains(
        "inventory"
    )

    assert "inventory" in driver.current_url