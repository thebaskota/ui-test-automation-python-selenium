import allure
import pytest

from base.web_driver_factory import WebDriverFactory
from testdata.settings.config import SettingsUpdaterLogger
from utils.logger import get_logger

logger = get_logger(__name__)

@pytest.fixture(scope="session", autouse=True)
def loading_configs():
    SettingsUpdaterLogger.log.info("Loading Configs, session level")

    yield
    logger.info("Running session level tearDown")


@pytest.fixture
def browser():
    driver = WebDriverFactory("chrome").get_webdriver_instance()
    try:
        yield driver
    finally:
        with allure.step("Closing Chrome"):
            driver.quit()
