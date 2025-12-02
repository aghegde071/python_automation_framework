from selenium.webdriver.common.by import By
from .base_page import BasePage
import time


class SearchResultsPage(BasePage):

    # Multiple title patterns used by Flipkart
    PRODUCT_TITLES = [
        (By.CSS_SELECTOR, "div.KzDlHZ"),
        (By.CSS_SELECTOR, "div._4rR01T"),
        (By.CSS_SELECTOR, "a[href*='samsung'] div"),
        (By.XPATH, "//div[contains(text(),'Samsung')]")
    ]

    def verify_product_name(self, expected_name):

        time.sleep(3)  # give page time to load

        all_products = []

        print("\n--- Trying multiple locators ---")

        # Try each locator until one returns products
        for locator in self.PRODUCT_TITLES:
            try:
                print(f"Trying locator: {locator}")
                products = self.driver.find_elements(*locator)

                if len(products) > 0:
                    print(f"FOUND {len(products)} products using {locator}")
                    all_products = products
                    break
                else:
                    print("→ 0 found for this locator")

            except:
                pass

        if not all_products:
            print("❌ No products found with any locator")
            return False

        print("\n--- PRODUCT LIST ---")
        for p in all_products:
            print(p.text)

        # Validate match
        for p in all_products:
            if expected_name.lower() in p.text.lower():
                print("\n✅ MATCH FOUND:", p.text)
                return True

        print("\n❌ NO MATCH FOUND")
        return False
