from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

class TestLogoutPage:

    def test_logout_positive_result(self, driver_logged_in):
        
        driver = driver_logged_in

        driver.find_element(*LOGOUT_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((LOGIN_AND_REGISTRY_BUTTON)))

        element = driver.find_element(*LOGIN_AND_REGISTRY_BUTTON).text
        
        assert element == 'Вход и регистрация'

        driver.quit()
