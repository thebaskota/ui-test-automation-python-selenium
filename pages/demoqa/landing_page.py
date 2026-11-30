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
        """Check the Elements card, browser title, and URL."""
        return self._matches_page(self.CARD_ELEMENTS, self.page_title, self.base_url)
    
    def _click_card(self, card_locator):
        """Shared click logic with explicit wait, can be modified later"""
        self.click(card_locator)
    
    def open_elements(self):
        self._click_card(self.CARD_ELEMENTS)
        from pages.demoqa.elements_page import ElementsPage
        return ElementsPage(self.driver)
