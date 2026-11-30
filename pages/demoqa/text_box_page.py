from base.demoqa_base import DemoQABase
from utils.logger import get_logger

class TextBoxPage(DemoQABase):
    """Page Object for the Login page, encapsulating locators and actions."""
    
    # --- Locators (3-tuple format: strategy, value, description) ---
    TEXT_BOX_TITLE = ("xpath", "//h1[contains(text(), 'Text Box')]", "Text Box Title")
    #input fields
    FULL_NAME = ("css", "input#userName", "Full Name Input")
    EMAIL = ("css", "input#userEmail", "Email Input")
    CURRENT_ADDRESS = ("css", "textarea#currentAddress", "Current Address Input")
    PERMANENT_ADDRESS = ("css", "textarea#permanentAddress", "Permanent Address Input")
    SUBMIT = ("css", "button#submit", "Submit Button")
    # output fields
    FULL_NAME_OUTPUT = ("css", "div#output #name", "Full Name Output")
    EMAIL_OUTPUT = ("css", "div#output #email", "Email Output")
    CURRENT_ADDRESS_OUTPUT = ("css", "div#output #currentAddress", "Current Address Output")
    PERMANENT_ADDRESS_OUTPUT = ("css", "div#output #permanentAddress", "Permanent Address Output")

    def __init__(self, driver):
        """Initializes the LoginPage with the WebDriver and logger.
        
        Args:
            driver: Selenium WebDriver instance.
        """
        super().__init__(driver)
        self.log = get_logger(self.__class__.__name__)  # Now logs as "LandingPage"
        self.url = f'{self.base_url}text-box'
        self.page_title = "DEMOQA"
    
    # --- Page Actions ---
    def open(self):
        """Navigates to the page's URL and returns the page object instance.
        
        Performs the following actions:
        1. Uses Selenium's get() method to open the specified URL (stored in self.url)
        2. Returns self to enable method chaining
        
        Returns:
            TextBoxPage: The current page object instance (self)
            
        Example:
            # Single line navigation and action
            TextBoxPage(driver).open().login("user", "pass")
            
            # Equivalent to:
            page = TextBoxPage(driver)
            page.open()
            page.login("user", "pass")
        """
        self.driver.get(self.url)
        return self
    
    def is_at(self):
        """Check the Text Box heading, browser title, and URL."""
        return self._matches_page(self.TEXT_BOX_TITLE, self.page_title, self.url)
    
    def submit_text(self, fullname: str, email:str, current_address: str, permanent_address: str):
        self.type(self.FULL_NAME, fullname)
        self.type(self.EMAIL, email)
        self.type(self.CURRENT_ADDRESS, current_address)
        self.type(self.PERMANENT_ADDRESS, permanent_address)
        self.click(self.SUBMIT)
    
    def check_output(self, fullname: str, email:str, current_address: str, permanent_address: str):
        expected_fields = (
            (self.FULL_NAME_OUTPUT, fullname),
            (self.EMAIL_OUTPUT, email),
            (self.CURRENT_ADDRESS_OUTPUT, current_address),
            (self.PERMANENT_ADDRESS_OUTPUT, permanent_address),
        )
        checks = []
        for locator, expected in expected_fields:
            strategy, selector, description = locator
            output = self.get_text(locator)
            if output is None:
                self.log.error(
                    "%s unavailable: expected %r from %s %r, got no readable text",
                    description, expected, strategy, selector,
                )
                checks.append(False)
                continue
            actual = output.split(":", 1)[-1].strip()
            checks.append(self._check_value(description, expected, actual))
        return all(checks)
