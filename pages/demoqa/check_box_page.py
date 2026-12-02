from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from base.demoqa_base import DemoQABase


class CheckBoxPage(DemoQABase):
    HOME = ("css", "[role='checkbox'][aria-label='Select Home']", "Home Check Box")
    RESULTS = ("css", "#result .text-success", "Selected Items")

    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, self.timeout)

    def open(self):
        self.driver.get(f"{self.base_url.rstrip('/')}/checkbox")
        return self

    def home_state(self):
        home = self.wait.until(EC.visibility_of_element_located(self.locator(self.HOME)))
        return home.get_dom_attribute("aria-checked")

    def select_home(self):
        by, selector = self.locator(self.HOME)
        self.wait.until(EC.element_to_be_clickable((by, selector))).click()
        self.wait.until(
            EC.visibility_of_element_located((by, f"{selector}[aria-checked='true']")),
            message="Expected Home to become checked (aria-checked='true') after clicking it",
        )

    def selected_items(self):
        results = self.wait.until(
            EC.visibility_of_all_elements_located(self.locator(self.RESULTS)),
            message="Expected visible selected items after checking Home",
        )
        return [result.text for result in results]
