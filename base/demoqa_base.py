from base.base_page import BasePage
from pages.locators.sidebar_locators import SidebarLocators
import testdata.ui_testdata as td


class DemoQABase(BasePage):
    """DemoQA-specific logic (e.g., handling their unique modals)."""
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = td.demoqa_test_data("base_url")
    
    def _matches_page(self, locator, expected_title, expected_url):
        element_present = self._check_element_present(locator)
        title_matches = self._check_value("Page title", expected_title, self.get_title())
        url_matches = self._check_value("Page URL", expected_url, self.get_current_url())
        return element_present and title_matches and url_matches

    def _check_element_present(self, locator):
        present = self.is_element_present(locator)
        if not present:
            strategy, selector, description = locator
            self.log.error(
                "%s missing: expected an element matching %s %r, got no matches",
                description, strategy, selector,
            )
        return present

    def _check_value(self, description, expected, actual):
        if actual == expected:
            return True
        self.log.error("%s mismatch: expected %r, got %r", description, expected, actual)
        return False

    def is_sidebar_visible(self):
        """Check that every sidebar section header is present."""
        section_headers = (
            SidebarLocators.ELEMENTS_SECTION_HEADER,
            SidebarLocators.FORMS_SECTION_HEADER,
            SidebarLocators.ALERTS_SECTION_HEADER,
            SidebarLocators.WIDGETS_SECTION_HEADER,
            SidebarLocators.INTERACTIONS_SECTION_HEADER,
            SidebarLocators.BOOK_STORE_SECTION_HEADER,
        )
        checks = [self._check_element_present(locator) for locator in section_headers]
        return all(checks)
