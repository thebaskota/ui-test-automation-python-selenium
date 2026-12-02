from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from base.demoqa_base import DemoQABase
from utils.logger import get_logger

class TextBoxPage(DemoQABase):
    """Page Object for the Login page, encapsulating locators and actions."""
    
    # --- Locators (3-tuple format: strategy, value, description) ---
    TEXT_BOX_TITLE = ("xpath", "//h1[contains(text(), 'Text Box')]", "Text Box Title")
    #input fields
    FULL_NAME = ("css", "input#userName", "Full Name Input")
    EMAIL = ("css", "input#userEmail", "Email Input")
    EMAIL_ERROR = ("css", "input#userEmail.field-error", "Email Validation Error")
    CURRENT_ADDRESS = ("css", "textarea#currentAddress", "Current Address Input")
    PERMANENT_ADDRESS = ("css", "textarea#permanentAddress", "Permanent Address Input")
    SUBMIT = ("css", "button#submit", "Submit Button")
    # output fields
    FULL_NAME_OUTPUT = ("css", "div#output #name", "Full Name Output")
    EMAIL_OUTPUT = ("css", "div#output #email", "Email Output")
    CURRENT_ADDRESS_OUTPUT = ("css", "div#output #currentAddress", "Current Address Output")
    PERMANENT_ADDRESS_OUTPUT = ("css", "div#output #permanentAddress", "Permanent Address Output")
    OUTPUT_ROWS = ("css", "div#output p", "Submitted Output Rows")

    def __init__(self, driver):
        """Initializes the LoginPage with the WebDriver and logger.
        
        Args:
            driver: Selenium WebDriver instance.
        """
        super().__init__(driver)
        self.log = get_logger(self.__class__.__name__)  # Now logs as "LandingPage"
        self.url = f'{self.base_url}text-box'
    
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
        """Check the Text Box URL and wait for the visible Text Box heading."""
        return self._matches_page(self.TEXT_BOX_TITLE, self.url)
    
    def submit_text(self, fullname: str, email:str, current_address: str, permanent_address: str):
        self.type(self.FULL_NAME, fullname)
        self.type(self.EMAIL, email)
        self.type(self.CURRENT_ADDRESS, current_address)
        self.type(self.PERMANENT_ADDRESS, permanent_address)
        self.click(self.SUBMIT)

    def wait_for_email_error(self):
        WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(self.locator(self.EMAIL_ERROR)),
            message="Expected a visible validation error on the email input",
        )

    def visible_output_rows(self):
        rows = self.driver.find_elements(*self.locator(self.OUTPUT_ROWS))
        return [row.text for row in rows if row.is_displayed()]
    
    def check_output(self, fullname: str, email:str, current_address: str, permanent_address: str):
        expected_fields = (
            (self.FULL_NAME_OUTPUT, fullname),
            (self.EMAIL_OUTPUT, email),
            (self.CURRENT_ADDRESS_OUTPUT, current_address),
            (self.PERMANENT_ADDRESS_OUTPUT, permanent_address),
        )
        wait = WebDriverWait(self.driver, self.timeout)
        checks = []
        for locator, expected in expected_fields:
            strategy, selector, description = locator
            try:
                element = wait.until(EC.visibility_of_element_located(self.locator(locator)))
            except TimeoutException:
                self.log.error(
                    "%s unavailable: expected %r from %s %r, got no visible output",
                    description, expected, strategy, selector,
                )
                checks.append(False)
                continue
            actual = element.text.split(":", 1)[-1].strip()
            checks.append(self._check_value(description, expected, actual))
        return all(checks)
