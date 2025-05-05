import boto3
import json

from botocore.exceptions import ParamValidationError
from utils.logger import get_logger


logger = get_logger(__name__)

# This assumes you have already whitelisted the IP of your test run server in aws parameter store. Reads the config from the .env file 
def get_parameters(ssm) -> dict:
    """
    Getting parameters from the Parameter Store
    :return: a parameter from the Parameter Store
    """
    results = ssm.describe_parameters()
    parameters = results.get('Parameters')

    while parameters:
        for parameter in results['Parameters']:
            yield parameter
        try:
            results = ssm.describe_parameters(NextToken=results.get('NextToken'))
            parameters = results.get('Parameters')
        except ParamValidationError:
            parameters = None


def check_app_in_parameter_store(ssm, apps_to_get_value):
    """
    used to check if the corresponding app has a parameter store
    :return:
    """
    apps_available_in_param_store = []
    for dict_ in get_parameters(ssm):
        param_name = dict_['Name']
        apps_available_in_param_store.append(param_name)

    return set(apps_available_in_param_store) == set(apps_to_get_value)


def get_aws_configs():
    """
    gets all the parameter store value and returns it as a single dictionary,
    similar to LOCAL_CONFIGS_SECRET in local_settings_secret
    just add the names of apps like below, and add respective values in parameter store
    """
    ssm = boto3.client('ssm', region_name='us-west-2')
    apps_to_get_param_store_value = ['DEMO_QA', 'INTERNET_APP']

    all_apps_present_in_param_store = check_app_in_parameter_store(ssm, apps_to_get_param_store_value)
    if all_apps_present_in_param_store is False:
        logger.error(""" not all apps present in aws param store or in utilities/aws_configs.py! """)
        raise Exception('not all apps present in aws param store or in utilities/aws_configs.py!')

    param_store_all_apps = {}

    for app in apps_to_get_param_store_value:
        # gets response for individual apps
        response = ssm.get_parameter(Name=f"/{app}", WithDecryption=True)

        try:
            json_response = json.loads(response['Parameter']['Value'])
            param_store_all_apps.update(json_response)
        except Exception as e:
            logger.error(f"Error converting downloaded ssm value to json : {e}")
            pass

    return param_store_all_apps
