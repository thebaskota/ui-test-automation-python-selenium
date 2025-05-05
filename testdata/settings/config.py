from testdata.settings.load_configs import get_configs
from utils.logger import get_logger

DEMO_QA = {}
INTERNET_APP = {}

locals().update(get_configs())


class SettingsUpdaterLogger:
    log = get_logger("SettingsUpdaterLogger")
