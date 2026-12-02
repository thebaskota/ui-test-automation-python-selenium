import allure
import pytest

from base.web_driver_factory import WebDriverFactory
from pages.demoqa.landing_page import LandingPage
from utils.logger import get_logger
from utils.status_tracker import StatusTracker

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

        yield
        with allure.step('Cleaning up test resources'):
            self.driver.quit()
            self.log.info("<-------------------- Test Complete--------------------->")

    @allure.description("The Elements card opens the Elements page")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_navigation_to_elements(self):
        with allure.step('Navigating to the DemoQA Landing Page'):
            self.landing_page.open()
            self.status_tracker.assert_true(self.landing_page.is_at(), "Navigation to Landing Page Check")

        with allure.step('Opening the Elements card'):
            elements_page = self.landing_page.open_elements()
            self.status_tracker.assert_true(elements_page.is_at(), "Navigation to Elements Page Check")
