import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from base.web_driver_factory import WebDriverFactory
from utils.logger import get_logger
from utils.status_tracker import StatusTracker


class TestALL:
    """Browser checks for selection controls and Shadow DOM content."""

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.driver = WebDriverFactory("chrome").get_webdriver_instance()
        self.wait = WebDriverWait(self.driver, 20)
        self.log = get_logger(self.__class__.__name__)
        self.status_tracker = StatusTracker(self.driver)

        yield
        with allure.step('Cleaning up test resources'):
            self.driver.quit()
            self.log.info("<-------------------- Test Complete--------------------->")

    @allure.description("Selecting Home checks the control and lists Home in the results")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_check_box(self):
        self.driver.get("https://demoqa.com/checkbox")
        home_selector = "[role='checkbox'][aria-label='Select Home']"
        home = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, home_selector)))
        initial_state = home.get_dom_attribute("aria-checked")
        self.status_tracker.assert_true(
            initial_state == "false",
            f"Expected Home to start unchecked (aria-checked='false'), got {initial_state!r}",
        )

        home.click()
        self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, f"{home_selector}[aria-checked='true']")),
            message="Expected Home to become checked (aria-checked='true') after clicking it",
        )
        results = self.wait.until(
            EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "#result .text-success")),
            message="Expected visible selected items after checking Home",
        )
        selected_items = [result.text for result in results]
        self.status_tracker.assert_true(
            "home" in selected_items,
            f"Expected 'home' in the selected results, got {selected_items!r}",
        )

    @allure.description("Yes becomes selected and appears in the result, while No is disabled")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_radio_button(self):
        self.driver.get("https://demoqa.com/radio-button")
        yes_label = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "label[for='yesRadio']")))
        yes_label.click()
        self.wait.until(
            EC.element_located_to_be_selected((By.ID, "yesRadio")),
            message="Expected the Yes radio input to be selected after clicking its label",
        )
        result = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".text-success")),
            message="Expected a visible radio selection result",
        )
        result_text = result.text
        self.status_tracker.assert_true(
            result_text == "Yes",
            f"Expected the radio result 'Yes', got {result_text!r}",
        )

        no_radio = self.driver.find_element(By.ID, "noRadio")
        self.status_tracker.assert_false(no_radio.is_enabled(), "Expected the No radio input to be disabled")
    
    @allure.description("The first shadow slot is visible and displays its assigned text")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_shadow_dom(self):
        self.driver.get("https://the-internet.herokuapp.com/shadowdom")
        host = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "my-paragraph")))
        slot = host.shadow_root.find_element(By.CSS_SELECTOR, "slot[name='my-text']")
        self.status_tracker.assert_true(slot.is_displayed(), "Expected the 'my-text' slot to be visible")

        assigned_text = self.driver.execute_script(
            "return arguments[0].assignedElements().map(element => element.innerText);", slot,
        )
        expected_text = ["Let's have some different text!"]
        self.status_tracker.assert_true(
            assigned_text == expected_text,
            f"Expected assigned slot text {expected_text!r}, got {assigned_text!r}",
        )
