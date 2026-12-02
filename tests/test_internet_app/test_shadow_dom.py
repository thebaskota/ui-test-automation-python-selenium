import allure

from pages.internet_app.shadow_dom_page import ShadowDomPage
from utils.status_tracker import StatusTracker


@allure.description("The first shadow slot is visible and displays its assigned text")
@allure.severity(allure.severity_level.CRITICAL)
def test_shadow_dom(browser):
    page = ShadowDomPage(browser).open()
    checks = StatusTracker(browser)

    slot = page.message_slot()
    checks.assert_true(slot.is_displayed(), "Expected the 'my-text' slot to be visible")

    assigned_text = page.assigned_text(slot)
    expected_text = ["Let's have some different text!"]
    checks.assert_true(
        assigned_text == expected_text,
        f"Expected assigned slot text {expected_text!r}, got {assigned_text!r}",
    )
