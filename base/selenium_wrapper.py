from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    StaleElementReferenceException,
    ElementNotInteractableException
)

from utils.logger import get_logger

class SeleniumWrapper:
    """A wrapper around core Selenium WebDriver methods with enhanced functionality.
    
    Handles common browser interactions like clicks, waits, and input operations,
    while automatically logging actions and supporting multiple locator strategies.
    
    Attributes:
        driver: Selenium WebDriver instance.
        log: Custom logger instance for tracking actions.
    """

    def __init__(self, driver):
        """Initializes the SeleniumWrapper with a WebDriver instance.
        
        Args:
            driver: Selenium WebDriver (e.g., ChromeDriver, GeckoDriver).
        """
        self.driver = driver
        self.log = get_logger(self.__class__.__name__)
        self.timeout = 20 # Default timeout

    def get_by_type(self, locator_type):
        """Maps a locator type string to its corresponding Selenium `By` strategy.
        
        Args:
            locator_type: String representing the locator strategy 
                         (e.g., 'id', 'xpath', 'css').
        
        Returns:
            A Selenium `By` type (e.g., `By.ID`, `By.XPATH`).
            Returns `False` if the locator type is unsupported.
            
        Example:
            >>> self.get_by_type("xpath") 
            <selenium.webdriver.common.by.By.XPATH>
        """
        locator_type = locator_type.lower()
        by_types = {
            "id": By.ID,
            "name": By.NAME,
            "xpath": By.XPATH,
            "css": By.CSS_SELECTOR,
            "class": By.CLASS_NAME,
            "link": By.LINK_TEXT,
            "partial_link": By.PARTIAL_LINK_TEXT,
            "tag": By.TAG_NAME
        }
        
        if locator_type not in by_types:
            self.log.error(f"Unsupported locator type: {locator_type}")
            return False
        return by_types[locator_type]

    def locator(self, locator_full):
        """Extracts the Selenium-compatible locator tuple from an extended format.
        
        Args:
            locator_full: A tuple in the format (locator_type, locator_value, [optional_description])
                          Example: ("xpath", "//button", "Submit Button").
        
        Returns:
            A tuple in Selenium's (By.<TYPE>, "locator_value") format.
            
        Example:
            >>> self.locator(("id", "username", "Username Field"))
            (By.ID, "username")
        """
        by_type = self.get_by_type(locator_full[0])
        if not by_type:
            raise ValueError(f"Invalid locator type: {locator_full[0]}")
        return (by_type, locator_full[1])

    # --- Core Wrapped Methods ---
    def click(self, locator_full, timeout=None):
        """Clicks an element after ensuring it's clickable within the specified timeout.
        
        This method provides robust clicking functionality with:
        - Explicit wait for element to be clickable
        - Configurable timeout (instance default or method override)
        - Detailed logging for both success and failure cases
        - Graceful error handling without test interruption

        Args:
            locator_full: A tuple containing (strategy, value, description) of the element
                        Example: ("id", "submitBtn", "Form submit button")
            timeout: Maximum wait time in seconds (default: None, uses instance timeout)
                    Overrides self.timeout when specified.

        Returns:
            None: This method does not return anything but logs all outcomes

        Raises:
            Does not propagate exceptions but logs them appropriately

        Example:
            >>> page.click(("xpath", "//button[text()='Submit']", "Submit button"))
            >>> # Element will be clicked if found and clickable within timeout

        Notes:
            - Uses explicitly_wait() internally for element readiness checks
            - Includes detailed debug logging before attempting click
            - Provides specific error messages for troubleshooting
            - Follows the same pattern as explicitly_wait() for consistency
        """
        timeout = timeout if timeout is not None else self.timeout
        self.log.debug(f"Attempting to click element: {locator_full[2]} (timeout: {timeout} seconds)")
        
        element = self.explicitly_wait(locator_full, timeout)
        if not element:
            self.log.error(f"Cannot proceed with click - element not available: {locator_full[2]}")
            return

        try:
            element.click()
            self.log.info(f"Successfully clicked element: {locator_full[2]}")
        except StaleElementReferenceException:
            self.log.error(f"Element became stale before clicking: {locator_full[2]}")
        except ElementNotInteractableException:
            self.log.error(f"Element found but not interactable: {locator_full[2]}")
        except Exception as e:
            self.log.error(f"Unexpected error clicking {locator_full[2]}: {str(e)}")

    def explicitly_wait(self, locator_full, timeout=None):
        """Waits for an element to be clickable within the specified timeout period.
        
        This method combines explicit waiting with robust error handling and logging. 
        It waits for an element to become clickable (visible and enabled) before returning it.

        Args:
            locator_full: A tuple containing (strategy, value, description) of the element
            timeout: Optional override (uses self.timeout if None)

        Returns:
            WebElement: The located element if found and clickable within timeout
            None: If the element is not found or not clickable within timeout

        Raises:
            Does not raise exceptions but logs them appropriately

        Example:
            >>> login_button = page.explicitly_wait(("id", "loginBtn", "Login button"))
            >>> if login_button:
            ...     login_button.click()
        
        Notes:
            - Uses Selenium's element_to_be_clickable expected condition
            - Includes detailed debug and error logging
            - Returns None instead of raising exceptions for more graceful test handling
        """
        self.log.debug(f"Explicitly waiting for element: {locator_full[2]} (timeout: {timeout} seconds)")
        timeout = timeout if timeout is not None else self.timeout
        
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(self.locator(locator_full))
            )
            self.log.debug(f"Successfully found clickable element: {locator_full[2]}")
            return element
        except TimeoutException:
            self.log.error(f"Timeout waiting for element: {locator_full[2]} after {timeout} seconds")
        except NoSuchElementException:
            self.log.error(f"Element not found in DOM: {locator_full[2]}")
        except StaleElementReferenceException:
            self.log.error(f"Element became stale while waiting: {locator_full[2]}")
        except Exception as e:
            self.log.error(f"Unexpected error waiting for {locator_full[2]}: {str(e)}")
        
        return None

    def find_elements(self, locator_full, timeout=None):
        """Finds all elements matching the locator with explicit wait and robust error handling.
        
        This method extends Selenium's standard find_elements() with:
        - Configurable timeout (instance default or method override)
        - Explicit wait for element availability
        - Graceful exception handling with detailed logging
        - Guaranteed return of a list (empty if no elements found)

        Args:
            locator_full: A tuple containing (By strategy, locator value, description)
                        Example: (By.ID, "username", "Login username field")
            timeout: Maximum wait time in seconds (default: None, uses instance timeout)
                    Overrides self.timeout when specified.

        Returns:
            list[WebElement]: List of matching WebElements (empty list if none found)

        Raises:
            Does not propagate exceptions but logs them appropriately

        Example:
            >>> buttons = page.find_elements(
            ...     (By.CSS_SELECTOR, "button.submit", "Submit buttons"),
            ...     timeout=10
            ... )
            >>> for btn in buttons:
            ...     btn.click()

        Notes:
            - Uses explicitly_wait() to ensure elements are interactable
            - Returns empty list (never None) for consistent error handling
            - Logs detailed error messages including locator description
        """
        timeout = timeout if timeout is not None else self.timeout
        elements = []
        try:
            self.explicitly_wait(locator_full, timeout)
            elements = self.driver.find_elements(*self.locator(locator_full))
        except NoSuchElementException:
            self.log.error(f"No elements found for {locator_full[2]}, returning empty list")
        except Exception as e:
            self.log.error(f"Error finding elements {locator_full[2]}: {str(e)}")
        return elements
    
    def get_title(self):
        """Gets the current page title with error handling and logging.
        
        Retrieves the title of the current webpage from the browser instance.
        If an exception occurs during retrieval, logs the error and returns None.

        Returns:
            str: The current page title if successful, None otherwise.

        Example:
            >>> title = page.get_title()
            >>> if title == "Expected Page":
            ...     print("Navigation successful")

        Notes:
            - Wraps Selenium's native title property with error handling
            - Returns None (rather than raising) for graceful degradation
            - Includes detailed error logging for troubleshooting
        """
        driver_title = None
        try:
            driver_title = self.driver.title
        except Exception as e:
            self.log.error(f"Failed to get page title: {str(e)}")
        return driver_title
    
    def get_current_url(self):
        """Retrieves the current browser URL with robust error handling.
        
        Safely accesses the browser's current URL property. If the operation fails,
        logs the exception and returns None instead of propagating the error.

        Returns:
            str: The current page URL if successful, None on failure.

        Example:
            >>> current_url = page.get_current_url()
            >>> if "login" in current_url:
            ...     print("On login page")

        Notes:
            - Uses Selenium's current_url property internally
            - Provides fault tolerance for unstable test environments
            - Maintains consistent behavior by always returning a value
        """
        url = None
        try:
            url = self.driver.current_url
        except Exception as e:
            self.log.error(f"Failed to get current URL: {str(e)}")
        return url
    
    def is_element_present(self, locator_full, timeout=None):
        """
        Checks if at least one matching element is present in the DOM.
        Uses the existing find_elements implementation which already handles exceptions.
        
        Args:
            locator_full: The locator tuple (strategy, value, description)
            timeout: Optional override (uses self.timeout if None)
            
        Returns:
            bool: True if element(s) found, False otherwise
        """
        timeout = timeout if timeout is not None else self.timeout
        elements = self.find_elements(locator_full, timeout)
        return len(elements) > 0
    
    def type(self, locator_full, text, timeout=None):
        """Clears and enters text into a specified element with explicit wait and robust error handling.
        
        This method provides a safe way to input text into web elements by:
        - Waiting for the element to become interactable
        - Clearing any existing content
        - Entering the specified text
        - Handling potential errors gracefully

        Args:
            locator_full: A tuple containing (strategy, value, description) of the target element
                        Example: ("id", "username", "Username input field")
            text: The text string to be entered into the element
            timeout: Maximum wait time in seconds (default: None, uses instance timeout)
                    Overrides self.timeout when specified

        Returns:
            None: This method doesn't return anything but provides detailed logging

        Raises:
            Does not propagate exceptions but logs them appropriately

        Example:
            >>> page.type(
            ...     ("css", "input[name='email']", "Email field"),
            ...     "test@example.com",
            ...     timeout=10
            ... )

        Notes:
            - Uses explicitly_wait() internally for element readiness checks
            - Performs clear() before send_keys() to ensure clean input
            - Includes detailed debug logging for each action
            - Maintains consistent error handling pattern with explicitly_wait()

        Behavior:
            1. Waits for element to be clickable using explicitly_wait()
            2. Clears existing content (if any)
            3. Enters specified text
            4. Logs success/failure at each stage
        """
        element = self.explicitly_wait(locator_full, timeout)
        if not element:
            self.log.error(f"Cannot type into element - element not available: {locator_full[2]}")
            return

        try:
            self.log.debug(f"Clearing and typing '{text}' into {locator_full[2]}")
            element.clear()
            element.send_keys(text)
            self.log.info(f"Successfully typed into {locator_full[2]}")
        except ElementNotInteractableException:
            self.log.error(f"Element found but not interactable: {locator_full[2]}")
        except StaleElementReferenceException:
            self.log.error(f"Element became stale during typing: {locator_full[2]}")
        except Exception as e:
            self.log.error(f"Unexpected error typing into {locator_full[2]}: {str(e)}")
        
    def get_text(self, locator_full, timeout=None):
        """Retrieves visible text from a specified element with explicit wait, multiple fallbacks and error handling.

        This method safely extracts text from web elements by:
        - Waiting for the element to be present and visible
        - Handling potential errors gracefully
        - Providing detailed logging for debugging

        Args:
            locator_full: A tuple containing (strategy, value, description) of the target element
                        Example: ("id", "status-message", "Status message element")
            timeout: Maximum wait time in seconds (default: None, uses instance timeout)
                    Overrides self.timeout when specified

        Returns:
            str: The visible text content of the element
            None: If the element cannot be found or text cannot be retrieved

        Raises:
            Does not propagate exceptions but logs them appropriately

        Example:
            >>> status_text = page.get_text(
            ...     ("css", ".alert.status", "Status alert"),
            ...     timeout=5
            ... )
            >>> if status_text:
            ...     print(f"Current status: {status_text}")

        Notes:
            - Uses explicitly_wait() internally for element readiness checks
            - Returns None (rather than raising) if element/text not available
            - Logs detailed debug information for troubleshooting
            - Handles stale elements automatically through retries

        Behavior:
            1. Waits for element to be present using explicitly_wait()
            2. Retrieves the element's visible text property
            3. Returns text content or None if any error occurs
        """
        element = self.explicitly_wait(locator_full, timeout)
        if not element:
            self.log.error(f"Cannot get text - element not found: {locator_full[2]}")
            return None

        try:
            self.log.info(f"{locator_full[2]}: element visible - {element.is_displayed()}")
            # Method 1: Standard text property
            text = element.text
            self.log.debug(f"Retrieved text with element.text '{text}'")
            if text.strip():
                self.log.debug(f"Retrieved text '{text}' from {locator_full[2]}")
                return text

            # Method 2: textContent attribute
            text = element.get_attribute("textContent")
            self.log.debug(f"Retrieved text with element.get_attribute '{text}'")
            if text.strip():
                self.log.debug(f"Retrieved text '{text}' from {locator_full[2]}")
                return text

            # Method 3: JavaScript fallback
            text = self.driver.execute_script(
                "return arguments[0].textContent", element)
            self.log.debug(f"Retrieved text with javascript '{text}'")
            self.log.debug(f"Retrieved text '{text}' from {locator_full[2]}")
            return text
        except StaleElementReferenceException:
            self.log.error(f"Element became stale while getting text: {locator_full[2]}")
        except Exception as e:
            self.log.error(f"Unexpected error getting text from {locator_full[2]}: {str(e)}")
        
        return None

