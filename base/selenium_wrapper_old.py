import logging
import os
import time

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

import utils.logger as logger


class SeleniumDriver:
    """
    It handles the common functionalities provided by selenium : click, explicit wait, screenshot, get title, sendkeys,
    clear keys and keeps the logs
    """

    log = logger.customlogger(logging.DEBUG)

    def __init__(self, driver):
        self.driver = driver

    def get_by_type(self, locator_type):
        """
        gets the corresponding By Type according to the locator
        :param locator_type:
        :return:
        """
        locator_type = locator_type.lower()
        if locator_type == "id":
            return By.ID
        elif locator_type == "name":
            return By.NAME
        elif locator_type == "xpath":
            return By.XPATH
        elif locator_type == "css":
            return By.CSS_SELECTOR
        elif locator_type == "class":
            return By.CLASS_NAME
        elif locator_type == "link":
            return By.LINK_TEXT
        else:
            self.log.info("Locator type" + locator_type + "not correct/supported")
        return False

    def screen_shot(self, result_message):
        """
        Takes a screenshot of the currently open web page

        :param result_message: message to be appended to the filename
        :return: None
        """
        file_name = result_message + "." + str(round(time.time() * 1000)) + ".png"
        if len(file_name) >= 200:
            file_name = str(round(time.time() * 1000)) + ".png"
        screen_shot_directory = os.path.join(os.path.dirname(__file__), '..', 'screenshots')
        destination_file = os.path.join(screen_shot_directory, file_name)

        try:
            if not os.path.exists(screen_shot_directory):
                os.makedirs(screen_shot_directory)
            self.driver.save_screenshot(destination_file)
            self.log.info(f"Screenshot saved to directory: {destination_file}")

        except Exception as e:
            self.log.error(f"### Cannot take screenshot due to exception: {e}")

    def locator(self, locator_full):
        """
        returns first and second element of a full locator without the log message

        :param locator_full: the full locator with log message
        :return: tuple (By.___ , locator)
        """
        by_type = self.get_by_type(locator_full[0])
        locator_only = (by_type, locator_full[1])
        return locator_only

    def get_title(self):
        driver_title = None
        try:
            driver_title = self.driver.title
        except Exception as e:
            self.log.error(f"### Cannot get driver title due to exception: {e}")

        return driver_title

    def get_current_url(self):
        url = None
        try:
            url = self.driver.current_url
        except Exception as e:
            self.log.error(f"### Cannot get current url due to exception: {e}")

        return url

    def element_click(self, element, element_name, sleep_time=0):
        """
        Provides the element to be clicked and logs the action as well.

        :param sleep_time: time to sleep after click
        :param element: Element to be clicked
        :param element_name: name to be logged

        :return: None
        """
        try:
            element.click()
            self.log.info(f"clicked on the element : {element_name}")
            if sleep_time > 0:
                self.sleep_and_log(sleep_time, "waiting for click action to happen")

        except Exception as e:
            self.log.error(f"### Cannot click on the element: {element_name} : due to exception: {e}")

    def click_with_locator(self, locator_full, sleep_time=0):
        """
        clicks on an element with the locator to be clicked and logs the action as well.

        :param sleep_time: time to sleep after click
        :param locator_full: Full Locator for the element to be clicked
        :return: None
        """
        element_name = locator_full[2]
        try:
            element = self.explicitly_wait(locator_full, 60)
            element.click()
            self.log.info(f"clicked on the element : {element_name}")
            if sleep_time > 0:
                self.sleep_and_log(sleep_time, "waiting for click action to happen")

        except Exception as e:
            self.log.error(f"### Cannot click on the element: {element_name} : due to exception: {e}")

    def send_keys_to_element(self, data, element, element_name):
        """
        Sends Keys to an element and logs it

        :param data: Keys to be sent
        :param element: Where to send the keys
        :param element_name: element name to be logged
        :return: None
        """
        try:
            element.send_keys(data)
            self.log.info(f"sent the data: {data} - on the element: {element_name}")
        except Exception as e:
            self.log.error(f"### Cannot send keys on the element: {element_name} due to exception: {e}")

    def send_keyboard_keys_to_element(self, data, element, key_name):
        """
        Sends Keyboard Keys to an element and logs it

        :param data: Keys to be sent
        :param element: Where to send the keys
        :param key_name: Key name to be logged
        :return: None
        """
        try:
            element.send_keys(data)
            self.log.info(f"sent the data: {key_name}")
        except Exception as e:
            self.log.error(f"### Cannot send keys on the element: {key_name} due to exception: {e}")

    def send_keys_to_locator(self, data, locator_full):
        """
        Sends Keys to an element and logs it

        :param data: Keys to be sent
        :param locator_full: locator to send the keys
        :return: None
        """
        try:
            element = self.explicitly_wait(locator_full, 60)
            element.send_keys(data)
            self.log.info(f"sent the data: {data} - on the element: {locator_full[2]}")
        except Exception as e:
            self.log.error(f"### Cannot send keys on the element: {locator_full[2]} due to exception: {e}")

    def clear_keys_from_element(self, element, element_name):
        """
        Clears the keys of an element and logs it

        :param element: the element which has to be cleared of its data
        :param element_name: element name to be logged
        :return: None
        """
        try:
            element.clear()
            self.log.info(f"cleared the data from the element : {element_name} ")
        except Exception as e:
            self.log.error(f"### Cannot clear data from the element : {element_name} due to exception: {e}")

    def clear_keys_from_locator(self, locator_full):
        """
        Clears the keys of an element and logs it

        :param locator_full: the locator of the element which has to be cleared of its data
        :return: None
        """
        try:
            element = self.explicitly_wait(locator_full, 60)
            # ActionChains(self.driver).key_down(Keys.CONTROL).perform()
            # ActionChains(self.driver).send_keys("a").perform()
            # ActionChains(self.driver).key_up(Keys.CONTROL).perform()
            # ActionChains(self.driver).send_keys(Keys.DELETE).perform()
            element.send_keys(Keys.CONTROL + "a")
            element.send_keys(Keys.DELETE)
            self.log.info(f"cleared the data from the element : {locator_full[2]} ")
        except Exception as e:
            self.log.error(f"### Cannot clear keys from the element: {locator_full[2]} due to exception: {e}")

    def explicitly_wait(self, locator_full, timeout=60):
        """
        a function to handle explicit wait, with log if it fails

        :param locator_full: the full locator for the element to be found
        :param timeout: time in secs, to explicitly wait, default 60 secs
        :return: web element with Locator -> locator
        """
        self.log.debug(f"Explicitly waiting for the element :{locator_full[2]}")

        exception_message = "couldn't start the loop"
        for retries in range(int(timeout / 2)):
            try:
                web_element = WebDriverWait(self.driver, 2).until(
                    expected_conditions.presence_of_element_located(self.locator(locator_full)))
                return web_element

            except Exception as e:
                time.sleep(0.5)
                exception_message = e
                self.log.info(f"Explicitly wait retry number: {retries} ")

        self.log.error(f"### Explicit wait for: {locator_full[2]} unsuccessful due to exception: {exception_message}")

    def wait_until_element_invisible(self, web_element, element_name, timeout=60):
        """
        a function to wait until a certain element is invisible, with log if it fails

        :param web_element: the element to be invisible
        :param element_name: the element name
        :param timeout: time in secs, to explicitly wait, default 60 secs
        :return: None
        """
        self.log.debug(f"waiting for the element :{element_name} to be invisible")

        for retries in range(int(timeout / 2)):
            try:
                WebDriverWait(self.driver, 2).until(expected_conditions.invisibility_of_element(web_element))
            except Exception as e:
                time.sleep(0.5)
                exception_message = e
                self.log.info(f"Element still visible: {retries} ")

    def wait_until_element_clickable(self, web_element="", element_name="", locator_full="", timeout=60):
        """
        a function to wait until a certain element is invisible, with log if it fails

        :param locator_full:
        :param web_element: the element to be invisible
        :param element_name: the element name
        :param timeout: time in secs, to explicitly wait, default 60 secs
        :return: None
        """
        if locator_full != "":
            mark = self.explicitly_wait(locator_full, timeout)
            self.log.debug(f"waiting for the element :{locator_full[2]} to be clickable")
        else:
            mark = web_element
            self.log.debug(f"waiting for the element :{element_name} to be clickable")
        self.log.info(mark)
        exception_message = "Cannot Start the Loop"
        for retries in range(int(timeout / 2)):
            try:
                WebDriverWait(self.driver, 2).until(expected_conditions.element_to_be_clickable(mark))
                return True
            except Exception as e:
                time.sleep(0.5)
                exception_message = e
                self.log.info(f"Element still non clickable: retry number: {retries} ")
        self.log.error(f"Element non clickable due to exception: {exception_message}")
        return False

    def find_elements(self, locator_full, timeout=60):
        """
        overrides find_elements to include explicit wait.
        :return:
        """
        elements = []
        try:
            self.explicitly_wait(locator_full, timeout)
            elements = self.driver.find_elements(*self.locator(locator_full))
        except NoSuchElementException:
            self.log.error(f"No elements found, returning empty list ")
        except Exception as e:
            self.log.error(f"### Cannot find elements on: {locator_full[2]} due to exception: {e}")
        return elements

    def sleep_and_log(self, sec, reason):
        """
        sleeps and logs for the specified second and reason

        :param sec: in secs
        :param reason: reason for sleep
        :return: none
        """
        self.log.info(f"Sleeping for {sec} secs. Reason: {reason}")
        time.sleep(sec)

    def page_has_loaded(self):
        """
        checks if the page is loaded within 90 secs and returns true if so.

        :return: True is page is loaded, False if not
        """
        try:
            WebDriverWait(self.driver, timeout=90, poll_frequency=0.5).until(
                lambda driver1: self.driver.execute_script(
                    "document.readyState === 'ready' || document.readyState === 'complete'"))
            return True
        except Exception as e:
            self.log.error(f"Page load check exception: {e}")
            return False

    def clear_all_cookies(self):
        """
        clears all cookies, to start with a fresh browser window

        :return:None
        """
        # TODO: Do this properly later with loops or some method,
        #  this will clear the cookies but won't work on situations where the cookies are still loading,
        #  they will be loaded after the cookies are  cleared thus not working
        try:
            # isLoaded =
            # self.driver.execute_script("return document.readyState === 'ready' || document.readyState === 'complete'")
            # self.log.info(f"Is Loaded Status :  {isLoaded}")
            # self.sleep_and_log(5, "Clearing cookies")
            self.driver.delete_all_cookies()
            self.log.info(f"<---cleared all cookies, starting a fresh session --->")
        except Exception as e:
            self.log.error(f"Cannot clear cookies due to exception: {e}")

    def hover_over_element(self, element, time_to_hover=5):
        """
        hovers over the element for 5 seconds with action class, Pass web-element

        :param time_to_hover: time to hover, default = 5
        :param element: web-element to be hovered over
        :return: None
        """
        try:
            hover = ActionChains(self.driver).move_to_element(element)
            hover.perform()
            self.sleep_and_log(time_to_hover, f"hovering for {time_to_hover} seconds")
        except Exception as e:
            self.log.error(f"Cannot hover over element due to exception: {e}")

    def get_text_from_element(self, element):
        """
        to get the text from the element
        :param element: element
        :return: text from element
        """
        try:
            text = element.text
            self.log.info(f"the text from element is: {text}")
        except Exception as e:
            self.log.error(f"cannot get text due to exception {e}")
            text = None
        return text

    def hover_with_javascript(self, css_selector, time_to_hover=5):
        """
        hovers over the element for 5 seconds with js, Pass css_selector, just the selector

        :param time_to_hover: time to hover, default = 5
        :param css_selector: css_selector to be hovered over
        :return: None
        """
        self.driver.execute_script(
            "document.querySelector('{css}').dispatchEvent(new MouseEvent('mouseover'));".format(css=css_selector))
        self.sleep_and_log(time_to_hover, f"hovering over element with locator:{css_selector}")

    def get_text_from_input_field_element(self, element):
        """
        to get the text from the element
        :param element: element
        :return: text from element
        """
        try:
            text = element.get_attribute("value")
            self.log.info(f"the text from input field is: {text}")
        except Exception as e:
            self.log.error(f"cannot get text due to exception {e}")
            text = None
        return text

    def get_text_from_locator(self, locator_full, timeout=60):
        """
        to get the text from the locator

        :param timeout:
        :param locator_full: full locator of the element
        :return: text from element
        """
        try:
            element = self.explicitly_wait(locator_full, timeout)
            text = element.text
            self.log.info(f"the text from element {locator_full[2]} is: {text}")
        except Exception as e:
            self.log.error(f"cannot get text due to exception {e}")
            text = None
        return text

    # def click_with_javascript(self, css_selector, time_to_hover=5):
    #     """
    #     clicks Pass css_selector, just the selector
    #
    #     :param time_to_hover: time to hover, default = 5
    #     :param css_selector: css_selector to be hovered over
    #     :return: None
    #     TODO: Fix this
    #     """
    #     self.driver.execute_script(
    #         "document.querySelector('{css}').dispatchEvent(new MouseEvent('mouseover'));".format(css=css_selector))
    #     self.sleep_and_log(time_to_hover, f"hovering over element with locator:{css_selector}")

    def refresh(self):
        """
        Refreshes the current page

        :return: None
        """
        self.driver.get(self.driver.current_url)

    def page_back(self):
        """
        Go back a page in browser

        :return:
        """
        self.driver.execute_script("window.history.go(-1)")

    def web_Scroll(self, direction="up", times=1):
        """
        Pass up to scroll up, down to scroll down

        :param times: how many times to scroll
        :param direction: "up" or "down"
        :return: None
        """
        for i in range(times):
            if direction == "up":
                # Scroll Up
                self.driver.execute_script("window.scrollBy(0, -1000);")
            if direction == "down":
                # Scroll Down
                self.driver.execute_script("window.scrollBy(0, 1000);")

    def scroll_to_bottom(self):
        """
        scrolls to the bottom of the page
        :return:
        """
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def dropdown_select_element(self, locator_full, selector, selector_type="index"):
        """
        pass the element and selector type and the selector for a dropdown

        :param selector_type: value, index or text
        :param locator_full: full locator with CSS selector
        :param selector: according to the selector type
        :return: None
        """
        self.explicitly_wait(locator_full, 60)
        try:
            element = self.driver.find_elements(*self.locator(locator_full))
            sel = Select(element[0])
            if selector_type == "value":
                sel.select_by_value(selector)
                time.sleep(1)
            elif selector_type == "index":
                sel.select_by_index(selector)
                time.sleep(1)
            elif selector_type == "text":
                sel.select_by_visible_text(selector)
                time.sleep(1)
            self.log.info(f"Element selected with selector: {selector} and selectorType: " + selector_type)

        except Exception as e:
            self.log.error(f"Element not selected with selector: {selector} and selectorType: {selector_type} due to "
                           f"exception {e}")

    def is_element_selected(self, element, element_name):
        """
            to find out if the radio button or checkbox element is selected or not
            :param element: element
            :param element_name: the element name to be logged
            :return: text from element
        """
        try:
            result = element.is_selected()
            if result:
                self.log.info(f"the element {element_name} is selected")
            else:
                self.log.info(f"the element {element_name} is Not selected")
            return result
        except Exception as e:
            self.log.error(f"cannot check if the element {element_name} is selected due to exception {e}")

    def switch_to_frame(self, frame_locator, timeout=60):
        """
        pass the iframe locator to switch to

        :param timeout:
        :param frame_locator:
        :return:
        """
        if len(self.find_elements(frame_locator, timeout)) > 0:
            self.log.info(f"Frame: {frame_locator[2]} :Found")
            try:
                locator = self.locator(frame_locator)
                WebDriverWait(self.driver, 1).until(expected_conditions.frame_to_be_available_and_switch_to_it(locator))
                self.log.info(f"Frame Found")
            except Exception as e:
                self.log.info(f"cannot click on the Frame due to exception: {e}")
        else:
            self.log.info(f"Frame: {frame_locator[2]} :Not Found")

    def switch_to_parent_frame(self):
        """
        switches back to parent frame

        :return: None
        """
        try:
            self.driver.switch_to.parent_frame()
        except Exception as e:
            self.log.info(f"cannot switch to parent frame due to exception: {e}")
