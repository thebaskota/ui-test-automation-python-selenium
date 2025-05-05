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
class TestALL:
    """
    This contains the tests for Elements page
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

    @allure.description("validates whether Check Box Page is Working")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_check_box(self):
        self.log.info("::: test_check_box")
        landing_page = LandingPage(self.driver)
        self.driver.get("https://demoqa.com/checkbox")
        home = ("css", "label[for='tree-node-home'] svg", "Home Check Box")
        home_ele = landing_page.explicitly_wait(home)
        self.log.info(f"{home_ele.get_attribute("class")}")
        home_ele.click()
        home_ele = landing_page.explicitly_wait(home)
        self.log.info(f"{home_ele.get_attribute("class")}")

        time.sleep(10)

        self.status_tracker.assert_final("test_login_with_valid_credentials")

    @allure.description("validates whether Check Box Page is Working")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_radio_button(self):
        self.log.info("::: test_radio_button")
        landing_page = LandingPage(self.driver)
        self.driver.get("https://demoqa.com/radio-button")
        yes = ("css", "label[for='yesRadio']", "Yes Radio Button")
        yes_ele = landing_page.explicitly_wait(yes)
        self.log.info(f"{yes_ele.get_attribute("class")}")
        yes_ele.click()
        yes_ele = landing_page.explicitly_wait(yes)
        self.log.info(f"{yes_ele.get_attribute("class")}")

        no = ("css", "label[for='noRadio']", "No Radio Button")
        no_ele = landing_page.explicitly_wait(no)
        self.log.info(f"{no_ele.get_attribute("class")}")
        no_ele.click()
        no_ele = landing_page.explicitly_wait(no)
        self.log.info(f"{no_ele.get_attribute("class")}")

        time.sleep(10)

        self.status_tracker.assert_final("test_login_with_valid_credentials")
    
    @allure.description("validates Shadow dom")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_shadow_dom(self):
        self.log.info("::: test_shadow_dom")
        landing_page = LandingPage(self.driver)
        self.driver.get("https://the-internet.herokuapp.com/shadowdom")
        paragraph = ("css", "my-paragraph", "My Paragraph")
        paragraph_ele = landing_page.explicitly_wait(paragraph)
        self.log.info(paragraph_ele.location)
        # Expand the shadow root
        shadow_root = self.driver.execute_script("return arguments[0].shadowRoot", paragraph_ele)
        self.log.info(shadow_root)
        
        # Verify content inside shadow DOM
        slot_content = shadow_root.find_element(By.CSS_SELECTOR, "slot")
        self.log.info(slot_content.is_displayed())
        self.log.info(slot_content.get_attribute("textContent"))

        # Get the slotted content from light DOM
        slotted_content = self.driver.find_elements(
            By.CSS_SELECTOR, 
            "my-paragraph > ul[slot='my-text'] li"
        )
        self.log.info(slotted_content[0].text)

        self.status_tracker.assert_final("test_shadow_dom")

    