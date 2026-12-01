import random

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class ProductsPage(BasePage):

    PRODUCT_NAMES = (
        By.CLASS_NAME,
        "inventory_item_name"
    )

    PRODUCT_PRICES = (
        By.CLASS_NAME,
        "inventory_item_price"
    )

    ADD_BUTTONS = (
        By.CSS_SELECTOR,
        "button.btn_inventory"
    )

    CART_BADGE = (
        By.CLASS_NAME,
        "shopping_cart_badge"
    )

    CART_LINK = (
        By.CLASS_NAME,
        "shopping_cart_link"
    )

    SORT_DROPDOWN = (
        By.CLASS_NAME,
        "product_sort_container"
    )

    def select_random_products(self, count=4):
        buttons = self.get_elements(
            self.ADD_BUTTONS
        )

        names = self.get_elements(
            self.PRODUCT_NAMES
        )

        prices = self.get_elements(
            self.PRODUCT_PRICES
        )

        indexes = random.sample(
            range(len(buttons)),
            count
        )

        selected_products = []

        for index in indexes:
            selected_products.append(
                {
                    "name": names[index].text,
                    "price": prices[index].text
                }
            )

            self.wait.until(
                EC.element_to_be_clickable(
                    buttons[index]
                )
            )

            buttons[index].click()

        return selected_products

    def wait_for_cart_count(self, expected_count):

        import time

        for _ in range(10):

            try:
                if self.get_cart_count() == str(expected_count):
                    return
            except:
                pass

            time.sleep(1)

        raise Exception(
            f"Expected cart count {expected_count} "
            f"but got {self.get_cart_count()}"
        )
    def get_cart_count(self):
        """
        Return current cart count.
        """

        badge = self.wait.until(
            EC.visibility_of_element_located(
                self.CART_BADGE
            )
        )

        return badge.text

    def open_cart(self):

        cart = self.wait.until(
            EC.element_to_be_clickable(
                self.CART_LINK
            )
        )

        cart.click()

        self.wait.until(
            EC.presence_of_element_located(
                (By.ID, "checkout")
            )
        )

    def sort_low_to_high(self):
        """
        Sort products by Price Low to High.
        """

        dropdown = self.wait.until(
            EC.visibility_of_element_located(
                self.SORT_DROPDOWN
            )
        )

        Select(dropdown).select_by_value(
            "lohi"
        )

    def sort_high_to_low(self):
        """
        Sort products by Price High to Low.
        """

        dropdown = self.wait.until(
            EC.visibility_of_element_located(
                self.SORT_DROPDOWN
            )
        )

        Select(dropdown).select_by_value(
            "hilo"
        )

    def sort_name_a_to_z(self):
        """
        Sort products Name A-Z.
        """

        dropdown = self.wait.until(
            EC.visibility_of_element_located(
                self.SORT_DROPDOWN
            )
        )

        Select(dropdown).select_by_value(
            "az"
        )

    def sort_name_z_to_a(self):
        """
        Sort products Name Z-A.
        """

        dropdown = self.wait.until(
            EC.visibility_of_element_located(
                self.SORT_DROPDOWN
            )
        )

        Select(dropdown).select_by_value(
            "za"
        )

    def get_product_prices(self):
        """
        Return all displayed prices.
        """

        prices = self.get_elements(
            self.PRODUCT_PRICES
        )

        return [
            float(
                price.text.replace("$", "")
            )
            for price in prices
        ]

    def get_product_names(self):
        """
        Return all displayed product names.
        """

        names = self.get_elements(
            self.PRODUCT_NAMES
        )

        return [
            name.text
            for name in names
        ]

