from python_automation_framework.pages.home_page import HomePage
from python_automation_framework.pages.search_results_page import SearchResultsPage
from python_automation_framework.pages.product_page import ProductPage


def test_add_to_cart(setup):
    driver = setup

    home = HomePage(driver)
    results = SearchResultsPage(driver)
    product = ProductPage(driver)

    # Step 1: Open Flipkart
    home.open_url("https://www.flipkart.com")
    home.close_login_popup()

    # Step 2: Search for product
    home.search_for_product("Samsung mobile")

    # Step 3: Click first product
    product.click_first_product()

    # Switch to new tab
    driver.switch_to.window(driver.window_handles[1])

    # Step 4: Add to cart
    product.add_to_cart()

    # Step 5: Go to cart
    product.go_to_cart()

    # Step 6: Validation
    assert "cart" in driver.current_url.lower()
    print("\n🛒 Product successfully added to Cart!")
