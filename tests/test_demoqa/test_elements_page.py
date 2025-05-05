import time

import allure
import pytest

from base.web_driver_factory import WebDriverFactory
from elements.demoqa.sidebar import SideBar
from pages.demoqa.landing_page import LandingPage
from pages.demoqa.text_box_page import TextBoxPage
from pages.locators.sidebar_locators import SidebarLocators
from utils.logger import get_logger
from utils.status_tracker import StatusTracker

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

@pytest.mark.skip()
class TestElementsPage:
    """
    This contains the tests for Elements page
    """
    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.driver = WebDriverFactory("chrome").get_webdriver_instance()
        self.landing_page = LandingPage(self.driver)
        self.sidebar = SideBar(self.driver)
        self.log = get_logger(self.__class__.__name__)
        self.status_tracker = StatusTracker(self.driver)

        yield
        with allure.step('Cleaning up test resources'):
            self.driver.quit()
            self.log.info("<-------------------- Test Complete--------------------->")
    
    @pytest.fixture
    def navigate_to_elements(self):
        with allure.step('Navigating to the DemoQA Landing Page'):
            self.landing_page.open()
            self.status_tracker.assert_true(self.landing_page.is_at(), "Navigation to Landing Page Check")
        with allure.step('Navigating to the Elements Page and Verifying Sidebar is visible'):
            elements_page = self.landing_page.open_elements()
            self.status_tracker.assert_true(elements_page.is_at(), "Navigation to Elements Page Check")
            self.status_tracker.assert_true(elements_page.is_sidebar_visible(), "Verify Sidebar is Visible")
            return elements_page

    @allure.description("validates whether Text Box Page is Working")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_text_box_input(self, navigate_to_elements):
        self.log.info("::: test_text_box_input")
        navigate_to_elements

        with allure.step('Navigating to the TextBox Page'):
            self.sidebar.navigate_to_sidebar(SidebarLocators.TEXT_BOX_MENU)
            text_box_page = TextBoxPage(self.driver)
            self.status_tracker.assert_true(text_box_page.is_at(), "Navigation to Text Box Page Check")
        
        with allure.step('Entering Details to the textbox and Submitting'):
            fullname = "Testing Full Name"
            email = "testing@email.com"
            current_address = "Testing Current Address"
            permanent_address = "Testing Permanent Address"
            text_box_page.submit_text(fullname, email, current_address, permanent_address)
        
        with allure.step('Verifying the inputs are correctly displayed'):
            self.status_tracker.assert_true(text_box_page.check_output(fullname, email, current_address, permanent_address), "Output Verification")

            time.sleep(10)

        self.status_tracker.assert_final("test_login_with_valid_credentials")

    