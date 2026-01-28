import random

from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.common.exceptions import TimeoutException

class TestPublishAnAd:

    def test_publish_an_ad_unauthorized_user(self, driver):
        
        driver.find_element(*PUBLISH_AN_AD_BUTTON).click()
        
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TITLE)))

        element = driver.find_element(*TITLE).text
        
        assert element == 'Чтобы разместить объявление, авторизуйтесь'

        driver.quit()

    def test_publish_an_ad_authorized_user(self, driver_logged_in):
        
        driver = driver_logged_in

        driver.find_element(*PUBLISH_AN_AD_BUTTON).click()
        new_title = f"Гарри Поттер и Кубок огня{random.randint(1, 9999999)}"
        driver.find_element(*NAME_INPUT).send_keys(new_title)
        driver.find_element(*DESCRIPTION_TEXTAREA).send_keys("Продаю книгу")
        driver.find_element(*PRICE_INPUT).send_keys("1500")
        driver.find_element(*CATEGORY_DROPDOWNMENU_BUTTON).click()
        driver.find_element(*BOOKS_CATEGORY_BUTTON).click()
        driver.find_element(*CITY_DROPDOWNMENU_BUTTON).click()
        driver.find_element(*EKB_CITY_BUTTON).click()
        driver.find_element(*BU_RADIO_BUTTON).click()
        driver.find_element(*PUBLISH_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((I_WANNA_BUY_INPUT)))

        driver.find_element(*AVATAR_BUTTON).click()
       
        while True:
            try:
                next_page_button = WebDriverWait(driver, 1).until(expected_conditions.visibility_of_element_located((NEXT_PAGE_BUTTON_NOT_DISABLED)))
                next_page_button.click()
            except TimeoutException:
                break

        card_description_locator = CARD_DESCRIPTION_BY_NAME_XPATH.format(new_title)
        card_description = driver.find_element(By.XPATH, card_description_locator).text

        assert card_description == new_title

        driver.quit()        
