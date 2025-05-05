from base.demoqa_base import DemoQABase
from pages.locators.sidebar_locators import SidebarLocators
from utils.logger import get_logger

class SideBar(DemoQABase):
    """Page Object for the SideBar, encapsulating locators and actions."""
    
    def __init__(self, driver):
        """Initializes the LoginPage with the WebDriver and logger.
        
        Args:
            driver: Selenium WebDriver instance.
        """
        super().__init__(driver)
        self.log = get_logger(self.__class__.__name__)  # Now logs as "SideBar"

    def navigate_to_sidebar(self, sidebar_item: SidebarLocators):
        self.explicitly_wait(sidebar_item).click()
    


    