from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):

    FIRST_NAME = (
        By.ID,
        "first-name"
    )

    LAST_NAME = (
        By.ID,
        "last-name"
    )

    ZIP_CODE = (
        By.ID,
        "postal-code"
    )

    CONTINUE_BUTTON = (
        By.ID,
        "continue"
    )

    FINISH_BUTTON = (
        By.ID,
        "finish"
    )

    COMPLETE_MESSAGE = (
        By.CLASS_NAME,
        "complete-header"
    )

    def enter_details(
            self,
            first_name,
            last_name,
            zip_code):

        self.enter_text(
            self.FIRST_NAME,
            first_name
        )

        self.enter_text(
            self.LAST_NAME,
            last_name
        )

        self.enter_text(
            self.ZIP_CODE,
            zip_code
        )

        self.click(
            self.CONTINUE_BUTTON
        )

    def finish_order(self):

        self.click(
            self.FINISH_BUTTON
        )

    def get_confirmation(self):

        return self.get_text(
            self.COMPLETE_MESSAGE
        )