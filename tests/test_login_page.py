from locators import *
import constants

class TestLoginPage:

    def test_login_page_positive_result(self, driver_logged_in):
        
        driver = driver_logged_in
        
        user = driver.find_element(*USER_TITLE).text

        assert driver.current_url == (constants.BASE_URL + constants.LOGIN_PATH)
        assert user == 'User.'

        driver.quit()
