import allure
import pytest

from base.web_driver_factory import WebDriverFactory
from pages.demoqa.text_box_page import TextBoxPage
from utils.logger import get_logger
from utils.status_tracker import StatusTracker


class TestElementsPage:
    """Browser checks for successful and invalid Text Box submissions."""

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.driver = WebDriverFactory("chrome").get_webdriver_instance()
        self.log = get_logger(self.__class__.__name__)
        self.status_tracker = StatusTracker(self.driver)

        yield
        with allure.step('Cleaning up test resources'):
            self.driver.quit()
            self.log.info("<-------------------- Test Complete--------------------->")
    
    @pytest.fixture
    def text_box_page(self):
        with allure.step('Opening the DemoQA Text Box page'):
            page = TextBoxPage(self.driver).open()
            self.status_tracker.assert_true(page.is_at(), "Navigation to Text Box Page Check")
        return page

    @allure.description("Submitting the Text Box form displays all four entered values")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_text_box_input(self, text_box_page):
        details = {
            "fullname": "Testing Full Name",
            "email": "testing@email.com",
            "current_address": "Testing Current Address",
            "permanent_address": "Testing Permanent Address",
        }
        with allure.step('Submitting valid Text Box details'):
            text_box_page.submit_text(**details)
        with allure.step('Verifying all four displayed values'):
            self.status_tracker.assert_true(text_box_page.check_output(**details), "Submitted Text Box values match")

    @allure.description("An invalid email is flagged and the Text Box form produces no results")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_text_box_rejects_invalid_email(self, text_box_page):
        with allure.step('Submitting a malformed email'):
            text_box_page.submit_text(
                fullname="Testing Full Name",
                email="invalid-email",
                current_address="Testing Current Address",
                permanent_address="Testing Permanent Address",
            )
        with allure.step('Checking the email validation error and empty output'):
            text_box_page.wait_for_email_error()
            output_rows = text_box_page.visible_output_rows()
            self.status_tracker.assert_true(
                not output_rows,
                f"Expected no submitted results for an invalid email, got {output_rows!r}",
            )
