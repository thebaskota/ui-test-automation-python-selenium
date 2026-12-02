# Python Selenium UI Test Automation

Browser tests written with Python, pytest, and Selenium WebDriver. The suite covers navigation, form submission and validation, selection controls, and Shadow DOM content on two public practice sites. [DemoQA](https://demoqa.com/) · [The Internet](https://the-internet.herokuapp.com/)

## Quick start

Install Python 3.12 and Google Chrome. The setup was verified on macOS. The tests need internet access to reach the demo sites, and the first run may download a matching ChromeDriver.

```bash
git clone https://github.com/thebaskota/ui-test-automation-python-selenium.git
cd ui-test-automation-python-selenium
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -m smoke --headless --strict-markers
```

The smoke run checks Elements navigation and valid Text Box submission. Expect **2 passed, 1 skipped, 4 deselected**. The skipped case is a test template.

Run all six active tests with `python -m pytest --headless --strict-markers`. For interactive debugging, run `python -m pytest -m smoke` to open Chrome.

## What the tests cover

| Scenario | Run | Expected behavior |
| --- | --- | --- |
| [Elements navigation](tests/test_demoqa/test_ladingpage.py) | Smoke | Clicking the Elements card opens `/elements` and the Text Box menu is visible. |
| [Valid Text Box submission](tests/test_demoqa/test_elements_page.py) | Smoke | The output displays the submitted name, email, and both addresses. |
| [Invalid Text Box email](tests/test_demoqa/test_elements_page.py) | Full suite | The email field is flagged and the form produces no visible output. |
| [Home checkbox](tests/test_demoqa/test_check_box.py) | Full suite | Home changes from unchecked to checked and appears in the results. |
| [Radio button](tests/test_demoqa/test_radio_button.py) | Full suite | Yes becomes selected and appears in the result. No is disabled. |
| [Shadow DOM](tests/test_internet_app/test_shadow_dom.py) | Full suite | The named slot is visible and contains the expected assigned text. |

## How the suite is organized

- The function-scoped `browser` fixture creates a Chrome session for each active test and quits it at teardown. [Browser fixture](tests/conftest.py) · [WebDriver factory](base/web_driver_factory.py)
- Site settings supply the base URLs. Page objects own the routes, locators, and browser actions. [Site settings accessors](testdata/ui_testdata.py) · [DemoQA page objects](pages/demoqa/) · [The Internet page objects](pages/internet_app/)
- The Text Box smoke test compares all four inputs with the visible output. The page object waits for each result and logs the expected and observed values when they differ. [Text Box smoke test](tests/test_demoqa/test_elements_page.py) · [Text Box page object](pages/demoqa/text_box_page.py)

## Optional reports

Add either or both report flags to save results from a run.

```bash
python -m pytest -m smoke --headless --strict-markers \
  --junitxml=artifacts/junit.xml \
  --alluredir=artifacts/allure-results
```

- `artifacts/junit.xml` records outcomes and timings for CI tools. [Pytest JUnit XML documentation](https://docs.pytest.org/en/stable/how-to/output.html#creating-junitxml-format-files)
- `artifacts/allure-results/` contains test steps and any screenshots captured by failed `StatusTracker` assertions. [Status tracker](utils/status_tracker.py)

To view the Allure results as an HTML report, run the command below with the optional Allure 2 CLI installed. Use a fresh results directory for each report or add `--clean-alluredir` to clear previous results before a run. [Allure pytest documentation](https://allurereport.org/docs/pytest/)

```bash
allure serve artifacts/allure-results
```

## GitHub Actions

The smoke workflow runs the two DemoQA checks in headless Chrome on pull requests targeting `main` and on pushes to `main`. The run summary provides a `selenium-smoke-results` artifact with JUnit XML and Allure results, including when a test fails. [Workflow](.github/workflows/selenium-smoke.yml)

## License

MIT. See [LICENSE](LICENSE).
