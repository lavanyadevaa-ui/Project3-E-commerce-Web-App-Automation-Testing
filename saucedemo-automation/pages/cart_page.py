from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CART_PRICES = (By.CLASS_NAME, "inventory_item_price")

    REMOVE_BUTTONS = (
        By.CSS_SELECTOR,
        "button[id*='remove']"
    )

    CHECKOUT_BUTTON = (
        By.ID,
        "checkout"
    )

    def get_cart_items(self):

        self.wait.until(
            EC.presence_of_all_elements_located(
                self.CART_ITEMS
            )
        )

        names = self.get_elements(
            self.CART_NAMES
        )

        prices = self.get_elements(
            self.CART_PRICES
        )

        items = []

        for name, price in zip(names, prices):
            items.append(
                {
                    "name": name.text,
                    "price": price.text
                }
            )

        return items

    def get_product_names(self):

        names = self.get_elements(
            self.CART_NAMES
        )

        return [name.text for name in names]

    def get_product_prices(self):

        prices = self.get_elements(
            self.CART_PRICES
        )

        return [price.text for price in prices]

    def get_cart_count(self):

        items = self.driver.find_elements(
            *self.CART_ITEMS
        )

        return len(items)

    def remove_first_item(self):

        items_before = self.get_cart_count()

        buttons = self.driver.find_elements(
            *self.REMOVE_BUTTONS
        )

        if buttons:

            buttons[0].click()

            self.wait.until(
                lambda d:
                len(
                    d.find_elements(
                        *self.CART_ITEMS
                    )
                ) == items_before - 1
            )

    def remove_item_by_name(
            self,
            product_name):

        items_before = self.get_cart_count()

        products = self.driver.find_elements(
            By.CLASS_NAME,
            "cart_item"
        )

        for product in products:

            name = product.find_element(
                By.CLASS_NAME,
                "inventory_item_name"
            ).text

            if name == product_name:

                product.find_element(
                    By.CSS_SELECTOR,
                    "button[id*='remove']"
                ).click()

                self.wait.until(
                    lambda d:
                    len(
                        d.find_elements(
                            *self.CART_ITEMS
                        )
                    ) == items_before - 1
                )

                break

    def remove_all_items(self):

        buttons = self.driver.find_elements(
            *self.REMOVE_BUTTONS
        )

        for button in buttons:
            self.driver.execute_script(
                "arguments[0].click();",
                button
            )

    def is_cart_empty(self):

        items = self.driver.find_elements(
            *self.CART_ITEMS
        )

        return len(items) == 0

    def click_checkout(self):

        self.click(
            self.CHECKOUT_BUTTON
        )

        self.wait.until(
            EC.url_contains(
                "checkout-step-one"
            )
        )

    def wait_until_cart_empty(self):

        self.wait.until(
            lambda d:
            len(
                d.find_elements(
                    *self.REMOVE_BUTTONS
                )
            ) == 0
        )