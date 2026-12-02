from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from base.demoqa_base import DemoQABase


class RadioButtonPage(DemoQABase):
    YES_LABEL = ("css", "label[for='yesRadio']", "Yes Radio Label")
    YES_INPUT = ("id", "yesRadio", "Yes Radio Input")
    NO_INPUT = ("id", "noRadio", "No Radio Input")
    RESULT = ("css", ".text-success", "Radio Selection Result")

    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, self.timeout)

    def open(self):
        self.driver.get(f"{self.base_url.rstrip('/')}/radio-button")
        return self

    def select_yes(self):
        self.wait.until(EC.element_to_be_clickable(self.locator(self.YES_LABEL))).click()
        self.wait.until(
            EC.element_located_to_be_selected(self.locator(self.YES_INPUT)),
            message="Expected the Yes radio input to be selected after clicking its label",
        )

    def selection_text(self):
        result = self.wait.until(
            EC.visibility_of_element_located(self.locator(self.RESULT)),
            message="Expected a visible radio selection result",
        )
        return result.text

    def is_no_enabled(self):
        return self.driver.find_element(*self.locator(self.NO_INPUT)).is_enabled()
