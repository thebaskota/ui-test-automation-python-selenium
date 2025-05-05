import time

import allure
import pytest

from base.selenium_wrapper import SeleniumWrapper
from base.web_driver_factory import WebDriverFactory
from pages.demoqa.landing_page import LandingPage
from utils.logger import get_logger
from utils.status_tracker import StatusTracker

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    StaleElementReferenceException,
    ElementNotInteractableException
)


class TestClassName:
    """
    This contains the tests for 
    """
    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.driver = WebDriverFactory("chrome").get_webdriver_instance()
        self.log = get_logger(self.__class__.__name__)
        self.status_tracker = StatusTracker(self.driver)

        yield
        with allure.step('Cleaning up test resources'):
            self.driver.quit()
            self.log.info("<-------------------- Test Complete--------------------->")

    @allure.description("validates ...")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_name(self):
        self.log.info("::: ")
        page = SeleniumWrapper(self.driver)
        
    