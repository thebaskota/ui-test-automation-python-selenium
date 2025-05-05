# Selenium Test Automation Framework

A modular, scalable framework using Python, Selenium, and the Page Object Model (POM) pattern.

## **Project Structure**
```bash
📦framework/
├── 📂base/                      # Core framework components
│   ├── base_page.py            # High-level page interactions
│   ├── selenium_wrapper.py     # Enhanced Selenium methods
│   └── web_driver_factory.py   # Driver setup (local/remote)
│
├── 📂pages/                    # Page Object Classes
│   ├── login_page.py           # Example: LoginPage
│   ├── home_page.py            # Example: HomePage
│   └── ...                     # Other pages
│
├── 📂locators/                 # Locator definitions
│   ├── common.py               # Shared locators (e.g., header/footer)
│   └── dynamic.py             # Locators with variables
│
├── 📂tests/                    # Test scripts
│   ├── test_login.py
│   └── ...
│
└── 📂utils/                    # Helpers
    ├── logger.py               # Custom logging
    └── config_reader.py        # Environment configs
```

---

## **1. Core Components**
### **`base/selenium_wrapper.py`**
Wraps Selenium methods with built-in waits and logging:
```python
class SeleniumWrapper:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click(self, locator):
        """Clicks an element after ensuring it's clickable."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()
```

### **`base/web_driver_factory.py`**
Handles driver instantiation:
```python
class WebDriverFactory:
    @staticmethod
    def get_driver(browser="chrome"):
        if browser == "chrome":
            return webdriver.Chrome()
        # Add other browsers (Firefox, Edge)
```

### **`base/base_page.py`**
Inherits `SeleniumWrapper` for page-specific workflows:
```python
class BasePage(SeleniumWrapper):
    def __init__(self, driver):
        super().__init__(driver)
```

---

## **2. Locators**
### **Page-Specific Locators**
Defined directly in page classes:
```python
# pages/login_page.py
class LoginPage(BasePage):
    USERNAME = (By.ID, "username", "Username Field")
    PASSWORD = (By.ID, "password", "Password Field")
```

### **Shared Locators**
Stored in `locators/common.py`:
```python
# locators/common.py
HEADER = (By.TAG_NAME, "header", "Global Header")
```

### **Dynamic Locators**
Generated at runtime in `locators/dynamic.py`:
```python
# locators/dynamic.py
def button_by_text(text):
    return (By.XPATH, f"//button[text()='{text}']", f"Button: {text}")
```

---

## **3. Usage Examples**
### **Page Object Class**
```python
# pages/login_page.py
from base.base_page import BasePage
from locators.common import HEADER

class LoginPage(BasePage):
    USERNAME = (By.ID, "username", "Username Field")

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.click(HEADER)  # Reused from common.py
```

### **Test Script**
```python
# tests/test_login.py
def test_login():
    driver = WebDriverFactory.get_driver()
    login_page = LoginPage(driver)
    login_page.login("user", "pass")
```

---

## **4. Key Features**
- **Separation of Concerns**:  
  - `SeleniumWrapper`: Low-level browser interactions.  
  - `BasePage`: Page workflows.  
  - Locators: Centralized for reusability.  
- **Dynamic Locators**: Generate locators with variables.  
- **Easy Scaling**: Add new pages without duplicating code.  

---

## **Setup**
1. Install dependencies:
   ```bash
   pip install selenium pytest
   ```
2. Run tests:
   ```bash
   pytest tests/ --browser=chrome
   ```

---

## **FAQ**
**Q: Why separate `SeleniumWrapper` and `BasePage`?**  
A: To reuse Selenium methods in non-page classes (e.g., utilities).  

**Q: How to add a new page?**  
1. Create `pages/new_page.py`.  
2. Define locators in the class or `locators/`.  
3. Inherit `BasePage`.  

---

## **Contributing**
1. Fork the repo.  
2. Add tests for new features.  
3. Submit a PR with updates to `README.md`.  

--- 

This structure ensures **maintainability** and **scalability** while keeping the codebase intuitive. For detailed examples, see the `examples/` directory.

---

Test sites used - 

https://the-internet.herokuapp.com
https://demoqa.com
