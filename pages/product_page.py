from selenium.webdriver.common.by import By
from .base_page import BasePage
import time


class ProductPage(BasePage):

    ADD_TO_CART_BTN = (By.XPATH, "//button[contains(.,'Add')]")
    GO_TO_CART_BTN = (By.XPATH, "//button[contains(.,'Go to cart')]")

    def click_first_product(self):
        """Click first product from search results"""

        print("\nTrying different product locators...")

        locators = [
            (By.CSS_SELECTOR, "div.rG5Slj"),
            (By.CSS_SELECTOR, "div._4rR01T"),
            (By.CSS_SELECTOR, "div.col.col-7-12"),
        ]

        for loc in locators:
            products = self.driver.find_elements(*loc)
            print(f"Trying locator: {loc}, Found: {len(products)}")

            if len(products) > 0:
                products[0].click()
                print("Clicked first product successfully!")
                time.sleep(2)
                return

        raise Exception("❌ No products found using all locators!")

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BTN)
        time.sleep(2)

    def go_to_cart(self):
        try:
            self.click(self.GO_TO_CART_BTN)
        except:
            pass
        time.sleep(3)
