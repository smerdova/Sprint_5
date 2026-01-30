import pytest
from tests import test_data
from tests import paths

from tests.locators import *
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(paths.BASE_URL)

    yield driver

    driver.quit()

@pytest.fixture
def driver_logged_in():
    driver = webdriver.Chrome()
    driver.get(paths.BASE_URL)

    driver.find_element(*LOGIN_AND_REGISTRY_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((EMAIL_INPUT)))

    driver.find_element(*EMAIL_INPUT).send_keys(test_data.EMAIL)
    driver.find_element(*PASSWORD_INPUT).send_keys(test_data.PASSWORD)
    driver.find_element(*LOGIN_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((AVATAR_BUTTON)))

    yield driver

    driver.quit()