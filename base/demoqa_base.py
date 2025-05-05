from base.base_page import BasePage
from pages.locators.sidebar_locators import SidebarLocators
import testdata.ui_testdata as td


class DemoQABase(BasePage):
    """DemoQA-specific logic (e.g., handling their unique modals)."""
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = td.demoqa_test_data("base_url")
    
    # DemoQA app customizations
    def is_sidebar_visible(self):
        checks = {
        "elements_section_visible": self.is_element_present(SidebarLocators.ELEMENTS_SECTION_HEADER),
        "forms_section_visible": self.is_element_present(SidebarLocators.FORMS_SECTION_HEADER),
        "alerts_section_visible": self.is_element_present(SidebarLocators.ALERTS_SECTION_HEADER),
        "widgets_section_visible": self.is_element_present(SidebarLocators.WIDGETS_SECTION_HEADER),
        "interactions_section_visible": self.is_element_present(SidebarLocators.INTERACTIONS_SECTION_HEADER),
        "book_store_section_visible": self.is_element_present(SidebarLocators.BOOK_STORE_SECTION_HEADER)
        }
        if not all(checks.values()):
            self.log.debug(f"Sidebar Not Visible: {checks}")
        return all(checks.values())
    
    