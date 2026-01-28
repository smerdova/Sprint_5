import random
import constants

from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

class TestRegistryPage:

    def test_registry_page_positive_result(self, driver):
        
        driver.find_element(*LOGIN_AND_REGISTRY_BUTTON).click()
        driver.find_element(*NO_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((EMAIL_INPUT)))

        new_email = f"some_email_{random.randint(1, 999999999)}@gmail.com"
        driver.find_element(*EMAIL_INPUT).send_keys(new_email)
        driver.find_element(*PASSWORD_INPUT).send_keys("some_password")
        driver.find_element(*SUBMITPASSWORD_INPUT).send_keys("some_password")
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((AVATAR_BUTTON)))
        
        user = driver.find_element(*USER_TITLE).text

        assert driver.current_url == (constants.BASE_URL + constants.REGISTRATION_PATH)
        assert user == 'User.'

        driver.quit()

    def test_registry_page_negative_result(self, driver):
        
        driver.find_element(*LOGIN_AND_REGISTRY_BUTTON).click()
        driver.find_element(*NO_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((EMAIL_INPUT)))

        driver.find_element(*EMAIL_INPUT).send_keys("some_email")
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((LOGIN_ERROR_TITLE)))
            
        error = driver.find_element(*LOGIN_ERROR_TITLE).text

        assert error == 'Ошибка'

        driver.quit()

    def test_registry_page_existing_user(self, driver):
        
        driver.find_element(*LOGIN_AND_REGISTRY_BUTTON).click()
        driver.find_element(*NO_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((EMAIL_INPUT)))

        driver.find_element(*EMAIL_INPUT).send_keys(constants.EMAIL)
        driver.find_element(*PASSWORD_INPUT).send_keys(constants.PASSWORD)
        driver.find_element(*SUBMITPASSWORD_INPUT).send_keys(constants.PASSWORD)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((LOGIN_ERROR_TITLE)))
            
        error = driver.find_element(*LOGIN_ERROR_TITLE).text

        assert error == 'Ошибка'

        driver.quit()
