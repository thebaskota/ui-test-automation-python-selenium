from run_environment_config import test_environment
from testdata.settings.config import DEMO_QA, INTERNET_APP

"""
    app_name_test_data to read the test data, mainly credentials which are separate for stag and prod
    app_name_test_config to read the test configuration, which are common to both stag and prod environments
"""


def demoqa_test_data(attribute):
    return DEMO_QA[test_environment][attribute]


def demoqa_test_config(attribute):
    return DEMO_QA["test_config"][attribute]


def internet_app_test_data(attribute):
    return INTERNET_APP[test_environment][attribute]


def internet_app_test_config(attribute):
    return INTERNET_APP["test_config"][attribute]
