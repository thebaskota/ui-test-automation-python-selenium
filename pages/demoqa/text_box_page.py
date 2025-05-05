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
        """Verifies the current page is the Text Box Page by checking:
        1. Unique header element is present
        2. Page title matches expected title
        3. URL matches expected URL
        
        Returns:
            bool: True if all checks pass, False otherwise.
        """
        checks = {
            "text_box_title_visible": self.is_element_present(self.TEXT_BOX_TITLE),
            "title_match": self.get_title() == self.page_title,
            "url_match": self.get_current_url() == self.url
        }
        if not all(checks.values()):
            self.log.debug(f"Page verification failed: {checks}")
        return all(checks.values())
    
    def submit_text(self, fullname: str, email:str, current_address: str, permanent_address: str):
        self.type(self.FULL_NAME, fullname)
        self.type(self.EMAIL, email)
        self.type(self.CURRENT_ADDRESS, current_address)
        self.type(self.PERMANENT_ADDRESS, permanent_address)
        self.click(self.SUBMIT)
    
    def check_output(self, fullname: str, email:str, current_address: str, permanent_address: str):
        fullname_output = self.get_text(self.FULL_NAME_OUTPUT)
        email_output = self.get_text(self.EMAIL_OUTPUT)
        current_address_output = self.get_text(self.CURRENT_ADDRESS_OUTPUT)
        permanent_address_output = self.get_text(self.PERMANENT_ADDRESS_OUTPUT)
        checks = {
            "fullname_output": fullname_output.split(":", 1)[-1].strip() == fullname,
            "email_output": email_output.split(":", 1)[-1].strip() == email,
            "current_address_output": current_address_output.split(":", 1)[-1].strip() == current_address,
            "permanent_address_output": permanent_address_output.split(":", 1)[-1].strip() == permanent_address,
        }
        if not all(checks.values()):
            self.log.debug(f"Output verification failed: {checks}")
        return all(checks.values())

    
    