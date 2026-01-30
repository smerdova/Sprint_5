from locators import *
import tests.test_data as test_data
import tests.paths as paths

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

class TestLoginPage:

    def test_login_page_positive_result(self, driver):
        driver.find_element(*LOGIN_AND_REGISTRY_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((EMAIL_INPUT)))
        driver.find_element(*EMAIL_INPUT).send_keys(test_data.EMAIL)
        driver.find_element(*PASSWORD_INPUT).send_keys(test_data.PASSWORD)
        driver.find_element(*LOGIN_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((AVATAR_BUTTON)))    
        user = driver.find_element(*USER_TITLE).text

        assert driver.current_url == (paths.BASE_URL + paths.LOGIN_PATH)
        assert user == 'User.'
