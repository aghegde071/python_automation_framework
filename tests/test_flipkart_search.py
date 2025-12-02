from python_automation_framework.pages.home_page import HomePage
from python_automation_framework.pages.search_results_page import SearchResultsPage
from python_automation_framework.pages.product_page import ProductPage


def test_search_mobile(setup):
    driver = setup

    home = HomePage(driver)
    results = SearchResultsPage(driver)

    # Step 1: Open Flipkart
    home.open_url("https://www.flipkart.com")

    # Step 2: Close login popup
    home.close_login_popup()

    # Step 3: Search for Samsung mobile
    home.search_for_product("Samsung mobile")

    # Step 4: Assert product results
    assert results.verify_product_name("Samsung") is True
