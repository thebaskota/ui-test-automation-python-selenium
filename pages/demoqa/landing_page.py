from selenium.webdriver.common.by import By
from base.demoqa_base import DemoQABase
from utils.logger import get_logger
import testdata.ui_testdata as td

class LandingPage(DemoQABase):
    """Page Object for the Login page, encapsulating locators and actions."""
    
    # --- Locators (3-tuple format: strategy, value, description) ---
    HEADER_LINK = ("css", "div#app a[href='https://demoqa.com']", "Header Link")
    CARD_ELEMENTS = ("xpath", "//h5[contains(text(), 'Elements')]", "Elements Card")

    def __init__(self, driver):
        """Initializes the LoginPage with the WebDriver and logger.
        
        Args:
            driver: Selenium WebDriver instance.
        """
        super().__init__(driver)
        self.log = get_logger(self.__class__.__name__)  # Now logs as "LandingPage"
        self.page_title = "DEMOQA"
    
    # --- Page Actions ---
    def open(self):
        """Navigates to the page's URL and returns the page object instance.
        
        Performs the following actions:
        1. Uses Selenium's get() method to open the specified URL (stored in self.url)
        2. Returns self to enable method chaining
        
        Returns:
            LandingPage: The current page object instance (self)
            
        Example:
            # Single line navigation and action
            LandingPage(driver).open().login("user", "pass")
            
            # Equivalent to:
            page = LandingPage(driver)
            page.open()
            page.login("user", "pass")
        """
        self.driver.get(self.base_url)
        return self
    
    def is_at(self):
        """Verifies the current page is the Landing Page by checking:
        1. Unique header element is present
        2. Page title matches expected title
        3. URL matches expected URL
        
        Returns:
            bool: True if all checks pass, False otherwise.
        """
        checks = {
        "elements_card_visible": self.is_element_present(self.CARD_ELEMENTS),
        "title_match": self.get_title() == self.page_title,
        "url_match": self.get_current_url() == self.base_url
        }
        if not all(checks.values()):
            self.log.debug(f"Page verification failed: {checks}")
        return all(checks.values())
    
    def _click_card(self, card_locator):
        """Shared click logic with explicit wait, can be modified later"""
        self.click(card_locator)
    
    def open_elements(self):
        self._click_card(self.CARD_ELEMENTS)
        from pages.demoqa.elements_page import ElementsPage
        return ElementsPage(self.driver)