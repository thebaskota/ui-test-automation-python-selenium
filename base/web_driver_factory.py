from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.ie.service import Service as IEService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from webdriver_manager.microsoft import IEDriverManager
from typing import Union
from run_environment_config import TEST_RUN_ON_SERVER
from utils.logger import get_logger

class WebDriverFactory:
    """Factory for creating and configuring WebDriver instances with automatic driver management."""
    
    def __init__(self, browser_name: str = "chrome", is_headless: bool = False):
        """
        Initialize the WebDriver factory.
        
        Args:
            browser_name: Name of the browser ('chrome', 'firefox', 'edge', 'ie')
            is_headless: Whether to run in headless mode
        """
        self.log = get_logger(self.__class__.__name__)
        self.browser = browser_name.lower()
        self.is_headless = is_headless
        self._validate_browser()

    def _validate_browser(self):
        """Validate the requested browser is supported."""
        supported_browsers = ['chrome', 'firefox', 'edge', 'ie']
        if self.browser not in supported_browsers:
            self.log.warning(f"Unsupported browser '{self.browser}'. Defaulting to Chrome.")
            self.browser = 'chrome'

    def _get_chrome_options(self) -> webdriver.ChromeOptions:
        """Configure Chrome options."""
        options = webdriver.ChromeOptions()
        if self.is_headless:
            options.add_argument('--headless=new')  # New headless mode in Chrome 109+
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
        options.add_argument('--disable-dev-shm-usage')  # For Docker/Linux environments
        return options

    def _get_firefox_options(self) -> webdriver.FirefoxOptions:
        """Configure Firefox options."""
        options = webdriver.FirefoxOptions()
        if self.is_headless:
            options.add_argument('--headless')
        options.add_argument('--width=1920')
        options.add_argument('--height=1080')
        return options

    def _get_remote_webdriver(self) -> webdriver.Remote:
        """Configure remote WebDriver (for server/cloud execution)."""
        options = {
            'chrome': webdriver.ChromeOptions(),
            'firefox': webdriver.FirefoxOptions()
        }.get(self.browser, webdriver.ChromeOptions())

        if self.is_headless:
            options.add_argument('--headless')
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-gpu')

        # For cloud providers like BrowserStack/Sauce Labs:
        # return webdriver.Remote(
        #     command_executor=os.getenv('REMOTE_URL'),
        #     options=options
        # )
        
        # For local Selenium Grid:
        return webdriver.Remote(
            command_executor='http://localhost:4444/wd/hub',
            options=options
        )

    def get_webdriver_instance(self) -> Union[
        webdriver.Chrome,
        webdriver.Firefox,
        webdriver.Edge,
        webdriver.Ie
    ]:
        """Create and return a configured WebDriver instance."""
        self.log.info(f"Creating {self.browser} WebDriver "
                    f"{'(headless)' if self.is_headless else ''}")
        
        try:
            if TEST_RUN_ON_SERVER:
                return self._get_remote_webdriver()

            if self.browser == "firefox":
                service = FirefoxService(GeckoDriverManager().install())
                options = self._get_firefox_options()
                driver = webdriver.Firefox(service=service, options=options)

            elif self.browser == "edge":
                service = EdgeService(EdgeChromiumDriverManager().install())
                driver = webdriver.Edge(service=service)

            elif self.browser == "ie":
                service = IEService(IEDriverManager().install())
                driver = webdriver.Ie(service=service)

            else:  # Chrome (default)
                service = ChromeService(ChromeDriverManager().install())
                options = self._get_chrome_options()
                driver = webdriver.Chrome(service=service, options=options)

            if not self.is_headless:
                driver.maximize_window()
            return driver

        except Exception as e:
            self.log.error(f"Failed to create WebDriver: {str(e)}")
            raise WebDriverException(f"Could not initialize {self.browser} driver") from e


class WebDriverException(Exception):
    """Custom exception for WebDriver-related errors."""
    pass


# Usage Example:

# Local Chrome
# chrome_driver = WebDriverFactory("chrome").get_webdriver_instance()

# Headless Firefox
# firefox_driver = WebDriverFactory("firefox", is_headless=True).get_webdriver_instance()

# Remote driver (when RUN_ON_SERVER=true)
# remote_driver = WebDriverFactory("chrome").get_webdriver_instance()