import time

import allure
import pytest

from base.web_driver_factory import WebDriverFactory
from pages.demoqa.landing_page import LandingPage
from utils.logger import get_logger
from utils.status_tracker import StatusTracker

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

@pytest.mark.skip()
@pytest.mark.usefixtures("loading_configs")
class TestLandingPage:
    """
    This contains the tests for landing page
    """
    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.driver = WebDriverFactory("chrome").get_webdriver_instance()
        self.landing_page = LandingPage(self.driver)
        self.log = get_logger(self.__class__.__name__)
        self.status_tracker = StatusTracker(self.driver)

        with allure.step('Navigating to the DemoQA Landing Page'):
            self.landing_page.open()
            self.status_tracker.assert_true(self.landing_page.is_at(), "Navigation to Landing Page Check")

        yield
        with allure.step('Cleaning up test resources'):
            self.driver.quit()
            self.log.info("<-------------------- Test Complete--------------------->")

    @allure.description("validates whether navigation to elements work")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_navigation_to_elements(self):
        self.log.info("::: test_page_title")

        with allure.step('Navigating to the Elements Page'):
            self.elements_page = self.landing_page.open_elements()
            self.status_tracker.assert_true(self.elements_page.is_at(), "Navigation to Elements Page Check")

        self.status_tracker.assert_final("test_login_with_valid_credentials")

    