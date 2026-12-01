from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def click(self, locator):
        """
        Wait for element to be clickable
        and then click.
        """
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    def enter_text(self, locator, text):
        """
        Wait for element to be visible,
        clear existing text and enter new text.
        """
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """
        Wait for element visibility
        and return text.
        """
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text

    def get_element(self, locator):
        """
        Return a single visible element.
        """
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def get_elements(self, locator):
        """
        Return list of present elements.
        """
        return self.wait.until(
            EC.presence_of_all_elements_located(locator)
        )

    def wait_for_visibility(self, locator):
        """
        Wait until element becomes visible.
        """
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator):
        """
        Wait until element becomes clickable.
        """
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_url_contains(self, text):
        """
        Wait until URL contains text.
        """
        self.wait.until(
            EC.url_contains(text)
        )

    def wait_for_text(self, locator, text):
        """
        Wait until element has specific text.
        """
        self.wait.until(
            EC.text_to_be_present_in_element(
                locator,
                text
            )
        )

    def is_element_displayed(self, locator):
        """
        Returns True if element is visible.
        """
        try:
            return self.wait.until(
                EC.visibility_of_element_located(
                    locator
                )
            ).is_displayed()
        except:
            return False

    def get_current_url(self):
        return self.driver.current_url

    def get_page_title(self):
        return self.driver.title
