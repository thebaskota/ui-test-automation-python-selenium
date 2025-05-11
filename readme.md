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
Here’s a polished `README.md` section for setting up and running tests with Python, Selenium, and Allure reports, including prerequisites:

---

## **Setup & Test Execution**

### **Prerequisites**
1. **Install Python** (v3.9+ recommended):  
   Download and install Python from [python.org](https://www.python.org/downloads/). Verify installation:
   ```bash
   python --version
   ```

2. **Install Java** (Required for Allure):  
   Download Java JDK from [Oracle](https://www.oracle.com/java/technologies/javase-jdk11-downloads.html) or use OpenJDK. Verify installation:
   ```bash
   java -version
   ```

3. **Install Allure Commandline**:  
   Follow the [official Allure installation guide](https://docs.qameta.io/allure/#_installing_a_commandline) for your OS.  
   Verify installation:
   ```bash
   allure --version
   ```

---

### **Project Setup**
1. **Create and activate a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

2. **Install dependencies** from `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

---

### **Running Tests**
1. **Execute tests with Pytest** and generate Allure results:
   ```bash
   pytest tests/ --alluredir=reports
   ```

2. **View Allure Report** (auto-opens in browser):
   ```bash
   allure serve reports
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

Test sites used - 

https://the-internet.herokuapp.com
https://demoqa.com

---
