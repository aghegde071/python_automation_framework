from selenium.webdriver.common.by import By
from python_automation_framework.pages.base_page import BasePage


class HomePage(BasePage):

    CLOSE_POPUP = (By.XPATH, "//button[contains(text(),'✕')]")
    SEARCH_BOX = (By.NAME, "q")
    SEARCH_BUTTON = (By.XPATH, "//button[@type='submit']")

    def close_login_popup(self):
        try:
            self.click(self.CLOSE_POPUP)
        except:
            pass  # popup may not always appear

    def search_for_product(self, product_name):
        self.type(self.SEARCH_BOX, product_name)
        self.click(self.SEARCH_BUTTON)
