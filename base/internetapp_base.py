from base.base_page import BasePage


class InternetAppBase(BasePage):
    """InternetApp-specific logic (e.g., auth flows)."""
    
    def __init__(self, driver):
        super().__init__(driver)
    
    # InternetApp customizations
    def handle_basic_auth(self, username, password):
        """Navigates through basic auth prompt."""
        self.driver.get(f"https://{username}:{password}@the-internet.herokuapp.com/basic_auth")