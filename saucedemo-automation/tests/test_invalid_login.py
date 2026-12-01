from pages.login_page import LoginPage


def test_invalid_login(driver):

    login = LoginPage(driver)

    login.login(
        "invalid_user",
        "wrong_password"
    )

    assert (
        "Epic sadface"
        in login.get_error_text()
    )