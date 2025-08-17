import unittest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.utils.browser_setup import initialize_browser
from src.config.settings import BASE_URL
from src.utils.export_to_word import export_results_to_word

class TestAmazonSearch(unittest.TestCase):
    def setUp(self):
        self.driver = initialize_browser()

    def close_popups(self):
        driver = self.driver
        popup_xpaths = [
            "//button[contains(., 'Continue shopping')]",
            "//input[@aria-label='Dismiss']",
            "//button[contains(., 'Dismiss')]",
            "//button[@data-action-type='DISMISS']"
        ]
        for xpath in popup_xpaths:
            try:
                btn = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable((By.XPATH, xpath))
                )
                btn.click()
            except Exception:
                pass

    def apply_brand_filter(self, brand="HP"):
        driver = self.driver
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "brandsRefinements"))
            )
            brand_xpath = f"//span[text()='{brand}']/preceding-sibling::div//input[@type='checkbox']"
            brand_checkbox = driver.find_element(By.XPATH, brand_xpath)
            driver.execute_script("arguments[0].click();", brand_checkbox)
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//div[@data-component-type='s-search-result']"))
            )
        except Exception:
            pass

    def test_search_product_with_filter_and_export(self):
        driver = self.driver
        driver.get(BASE_URL)
        self.close_popups()

        # Reduced wait time to 5 seconds
        search_box = WebDriverWait(driver, 2).until(
            EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
        )
        search_box.send_keys("laptop")
        search_box.send_keys(Keys.RETURN)
        self.close_popups()

        self.apply_brand_filter("HP")

        try:
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.XPATH, "//div[@data-component-type='s-search-result']"))
            )
            products = driver.find_elements(
                By.XPATH, "//div[@data-component-type='s-search-result']"
            )
            results = []
            for prod in products[:10]:
                title = prod.find_element(By.XPATH, ".//h2//span").text

                # Improved price extraction with INR symbol
                price = "N/A"
                try:
                    price_elem = prod.find_element(By.XPATH, ".//span[@class='a-price']")
                    price_text = price_elem.text.replace('\n', '.').replace('₹', '').strip()
                    price = f"₹{price_text}"
                except Exception:
                    try:
                        price_whole = prod.find_element(By.XPATH, ".//span[@class='a-price-whole']").text
                        price_fraction = prod.find_element(By.XPATH, ".//span[@class='a-price-fraction']").text
                        price = f"₹{price_whole}.{price_fraction}"
                    except Exception:
                        pass

                # Improved rating extraction
                # Improved rating extraction
                rating = "N/A"
                try:
                    # Try to find the span with class 'a-icon-alt' which usually contains the rating text
                    rating_elem = prod.find_element(By.XPATH, ".//span[contains(@class, 'a-icon-alt')]")
                    rating_text = rating_elem.get_attribute("innerHTML").strip()
                    if "out of 5 stars" in rating_text:
                        rating = rating_text
                except Exception:
                    pass

                results.append({"title": title, "price": price, "rating": rating})

            self.assertTrue(len(results) > 0, "No products found after filter.")

            export_results_to_word(results, "amazon_laptops_hp.docx")

        except Exception as e:
            print(driver.page_source)
            self.fail(f"Test failed due to: {e}")

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()