from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from base.internetapp_base import InternetAppBase


class ShadowDomPage(InternetAppBase):
    HOST = (By.CSS_SELECTOR, "my-paragraph")
    SLOT = (By.CSS_SELECTOR, "slot[name='my-text']")

    def open(self):
        self.driver.get(f"{self.base_url.rstrip('/')}/shadowdom")
        return self

    def message_slot(self):
        host = WebDriverWait(self.driver, self.timeout).until(EC.presence_of_element_located(self.HOST))
        return host.shadow_root.find_element(*self.SLOT)

    def assigned_text(self, slot):
        return self.driver.execute_script(
            "return arguments[0].assignedElements().map(element => element.innerText);", slot,
        )
