import allure

from pages.demoqa.check_box_page import CheckBoxPage
from utils.status_tracker import StatusTracker


@allure.description("Selecting Home checks the control and lists Home in the results")
@allure.severity(allure.severity_level.CRITICAL)
def test_check_box(browser):
    page = CheckBoxPage(browser).open()
    checks = StatusTracker(browser)

    initial_state = page.home_state()
    checks.assert_true(
        initial_state == "false",
        f"Expected Home to start unchecked (aria-checked='false'), got {initial_state!r}",
    )

    page.select_home()
    selected_items = page.selected_items()
    checks.assert_true(
        "home" in selected_items,
        f"Expected 'home' in the selected results, got {selected_items!r}",
    )
