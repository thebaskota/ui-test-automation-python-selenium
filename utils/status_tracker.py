import logging
import allure

from allure_commons.types import AttachmentType

from base.selenium_wrapper import SeleniumWrapper
from utils.logger import get_logger

"""
A class for checkpoints and logging them as well as assertion
"""


class StatusTracker(SeleniumWrapper):
    
    def __init__(self, driver):
        super().__init__(driver)
        self.result_list = []
        self.log = get_logger(self.__class__.__name__)

    def soft_assert_true(self, result, result_message):
        """
        Soft Assert for false
        logs everything for false soft assertions.
        Should only be called if the test should continue even if the checkpoint fails.

        :param result: result from the methods below
        :param result_message: message from the methods below
        :return: None
        """
        try:
            if result is not None:
                if result:
                    self.result_list.append("PASS")
                    self.log.info(f"### VERIFICATION SUCCESSFUL :: {result_message}")
                else:
                    self.result_list.append("FAIL")
                    self.log.error(f"### VERIFICATION FAILED :: {result_message}")
                    self.log.info(f"error at url : {self.get_current_url()}")
                    allure.attach(self.driver.get_screenshot_as_png(),
                                  name="Screenshot", attachment_type=AttachmentType.PNG)
            else:
                self.result_list.append("FAIL")
                self.log.error(f"### VERIFICATION FAILED :: {result_message}")
                self.log.info(f"error at url : {self.get_current_url()}")
                allure.attach(self.driver.get_screenshot_as_png(),
                              name="Screenshot", attachment_type=AttachmentType.PNG)
        except Exception as e:
            self.result_list.append("FAIL")
            self.log.error(f"### EXCEPTION OCCURRED :: {e}")
            self.log.info(f"error at url : {self.get_current_url()}")
            allure.attach(self.driver.get_screenshot_as_png(),
                          name="Screenshot", attachment_type=AttachmentType.PNG)

    def assert_true(self, result, result_message):
        """
        Hard Assert for True
        Marks the intermediate result of a Positive verification point in the test case.
        call this for a Positive hard assert in the test

        :param result: result of a test, should be true or false
        :param result_message: the message to be logged
        :return: None
        """
        if result:
            self.result_list.append("PASS")
            self.log.info(f"### VERIFICATION SUCCESSFUL :: {result_message}")
            assert True
        else:
            self.result_list.append("FAIL")
            self.log.error(f"### VERIFICATION FAILED :: {result_message}")
            self.log.info(f"error at url : {self.get_current_url()}")
            allure.attach(self.driver.get_screenshot_as_png(), name="Screenshot", attachment_type=AttachmentType.PNG)
            assert False, result_message

    def assert_false(self, result, result_message):
        """
        Hard Assert for False
        Marks the intermediate result of a negative verification point in the test case.
        call this for a negative hard assert in the test

        :param result: result of a test, should be true or false
        :param result_message: the message to be logged
        :return: None
        """
        if result is False:
            self.result_list.append("PASS")
            self.log.info(f"### VERIFICATION SUCCESSFUL :: {result_message}")
            assert True
        else:
            self.result_list.append("FAIL")
            self.log.error(f"### VERIFICATION FAILED :: {result_message}")
            self.log.info(f"error at url : {self.get_current_url()}")
            allure.attach(self.driver.get_screenshot_as_png(), name="Screenshot", attachment_type=AttachmentType.PNG)
            assert False, result_message

    def soft_assert_false(self, result, result_message):
        """
        Soft Assert for false
        logs everything for false soft assertion.
        Should only be called if the test should continue even if the checkpoint fails.

        :param result: result from the methods below
        :param result_message: message from the methods below
        :return: None
        """
        try:
            if result is not None:
                if result is False:
                    self.result_list.append("PASS")
                    self.log.info(f"### VERIFICATION SUCCESSFUL :: {result_message}")
                else:
                    self.result_list.append("FAIL")
                    self.log.error(f"### VERIFICATION FAILED :: {result_message}")
                    self.log.info(f"error at url : {self.get_current_url()}")
                    allure.attach(self.driver.get_screenshot_as_png(),
                                  name="Screenshot", attachment_type=AttachmentType.PNG)
            else:
                self.result_list.append("FAIL")
                self.log.error(f"### VERIFICATION FAILED :: {result_message}")
                self.log.info(f"error at url : {self.get_current_url()}")
                allure.attach(self.driver.get_screenshot_as_png(),
                              name="Screenshot", attachment_type=AttachmentType.PNG)
        except Exception as e:
            self.result_list.append("FAIL")

            self.log.error(f"### EXCEPTION OCCURRED :: {e}")
            self.log.info(f"error at url : {self.get_current_url()}")
            allure.attach(self.driver.get_screenshot_as_png(), name="Screenshot", attachment_type=AttachmentType.PNG)

    def assert_final(self, result_message):
        """
        Marks the final result of the verification point in a test case for soft asserts.
        This needs to be called at last in a test case which uses soft assert.

        :param result_message: the message to be logged
        :return: None
        """
        if "FAIL" in self.result_list:
            self.result_list.clear()
            self.log.error(f"### TEST FAILED :: {result_message}")
            assert False, result_message
        else:
            self.result_list.clear()
            self.log.info(f"### TEST PASSED :: {result_message}")
            assert True
