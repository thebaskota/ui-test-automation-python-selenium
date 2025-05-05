# parses the configs from the parameter store and assigns them to the IMPORTED_CONFIGS variables

from run_environment_config import TEST_RUN_ON_SERVER
from testdata.settings.local_settings import LOCAL_CONFIGS
from utils.aws_configs import get_aws_configs
from utils.logger import get_logger
from utils.dict_utils import update_dict

logger = get_logger(__name__)

def load_local_config():
    local_settings = {}
    try:
        from testdata.settings.local_settings_secret import LOCAL_CONFIGS_SECRET
        logger.warning("LOCAL CONFIGS have been initialized!")
        local_settings = LOCAL_CONFIGS_SECRET
    except ModuleNotFoundError:
        logger.error("""
                Local Settings not found!
                In Local: create a local_settings.py file using local_settings_example.py file.
                In server: ignore this message, settings are imported from AWS Parameter Store.
                """)
    return local_settings


def load_aws_config():
    parameter_store_settings = {}
    try:
        parameter_store_settings = get_aws_configs()
        logger.warning("BE AWARE: You are Using PARAMETER STORE CONFIGS")
    except ModuleNotFoundError:
        logger.error("""
        Aws Settings not found!
        In local: ignore this message. Make sure you have all necessary settings on local_settings.py file.
        In server: You Must FIX this
        """)
    return parameter_store_settings


def get_configs():
    if TEST_RUN_ON_SERVER:
        loaded_configs_secret = load_aws_config()
    elif TEST_RUN_ON_SERVER is False:
        loaded_configs_secret = load_local_config()
    else:
        raise Exception(f'test_run_on_server should be true or false on run_environment_config.py file')

    combined_settings = update_dict(LOCAL_CONFIGS, loaded_configs_secret)
    return combined_settings
