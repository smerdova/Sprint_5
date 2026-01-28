import pytest
from tests import constants

from tests.locators import *
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(constants.BASE_URL)

    return driver

@pytest.fixture
def driver_logged_in():
    driver = webdriver.Chrome()
    driver.get(constants.BASE_URL)

    driver.find_element(*LOGIN_AND_REGISTRY_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((EMAIL_INPUT)))

    driver.find_element(*EMAIL_INPUT).send_keys(constants.EMAIL)
    driver.find_element(*PASSWORD_INPUT).send_keys(constants.PASSWORD)
    driver.find_element(*LOGIN_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((AVATAR_BUTTON)))

    return driver