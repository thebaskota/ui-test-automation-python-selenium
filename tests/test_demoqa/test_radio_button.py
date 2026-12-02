import allure

from pages.demoqa.radio_button_page import RadioButtonPage
from utils.status_tracker import StatusTracker


@allure.description("Yes becomes selected and appears in the result, while No is disabled")
@allure.severity(allure.severity_level.CRITICAL)
def test_radio_button(browser):
    page = RadioButtonPage(browser).open()
    checks = StatusTracker(browser)

    page.select_yes()
    result_text = page.selection_text()
    checks.assert_true(
        result_text == "Yes",
        f"Expected the radio result 'Yes', got {result_text!r}",
    )
    checks.assert_false(page.is_no_enabled(), "Expected the No radio input to be disabled")
