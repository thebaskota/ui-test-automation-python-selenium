import allure
import pytest

from pages.demoqa.landing_page import LandingPage
from utils.status_tracker import StatusTracker


class TestLandingPage:
    @allure.description("The Elements card opens the Elements page")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_navigation_to_elements(self, browser):
        landing_page = LandingPage(browser)
        checks = StatusTracker(browser)
        with allure.step('Navigating to the DemoQA Landing Page'):
            landing_page.open()
            checks.assert_true(landing_page.is_at(), "Navigation to Landing Page Check")

        with allure.step('Opening the Elements card'):
            elements_page = landing_page.open_elements()
            checks.assert_true(elements_page.is_at(), "Navigation to Elements Page Check")
