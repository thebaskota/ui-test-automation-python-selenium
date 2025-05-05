from base.selenium_wrapper import SeleniumWrapper
from utils.logger import get_logger


class BasePage(SeleniumWrapper):  # Inherit SeleniumWrapper
    def __init__(self, driver):
        super().__init__(driver)  # Initialize SeleniumWrapper
        self.log = get_logger(self.__class__.__name__)  # Logs as "BasePage"
    
    # Page-specific methods