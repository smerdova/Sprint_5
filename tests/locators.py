from selenium.webdriver.common.by import By

# Заголовок страницы
LOGIN_AND_REGISTRY_BUTTON = (By.XPATH, ".//div[@class='header_flexRow__Xdqv1']/button[text()='Вход и регистрация']")
AVATAR_BUTTON = (By.CLASS_NAME, "circleSmall")
LOGOUT_BUTTON = (By.XPATH, ".//div[@class='columnSmall']/button[@class='spanGlobal btnSmall']")
USER_TITLE = (By.XPATH, ".//div[@class='columnSmall']/h3[@class='profileText name']")
PUBLISH_AN_AD_BUTTON = (By.XPATH, ".//div[@class='header_flexRow__Xdqv1']/button[@class='buttonPrimary inButtonText undefined inButtonText']")
I_WANNA_BUY_INPUT = (By.XPATH, ".//input[@placeholder='Я хочу купить...']")

# Страница логина
EMAIL_INPUT = (By.NAME, "email")
PASSWORD_INPUT = (By.NAME, "password")
LOGIN_BUTTON = (By.XPATH, ".//div[@class='popUp_buttonRow__+W8JD']/button[text()='Войти']")
TITLE = (By.XPATH, ".//div[@class='popUp_titleRow__M7tGg']/h1[text()='Чтобы разместить объявление, авторизуйтесь']")

# Страница регистрации
NO_ACCOUNT_BUTTON = (By.XPATH, ".//div[@class='popUp_buttonRow__+W8JD']/button[text()='Нет аккаунта']")
SUBMITPASSWORD_INPUT = (By.NAME, "submitPassword")
LOGIN_ERROR_TITLE = (By.XPATH, ".//div[@class='popUp_inputColumn__RgD8n']/div/span[@class='input_span__yWPqB' and text()='Ошибка']")
CREATE_ACCOUNT_BUTTON = (By.XPATH, ".//div[@class='popUp_buttonRow__+W8JD']/button[text()='Создать аккаунт']")

# Страница размещения объявления
NAME_INPUT = (By.NAME, "name")
CATEGORY_DROPDOWNMENU_BUTTON = (By.XPATH, ".//input[@name='category']/following-sibling::button")
BOOKS_CATEGORY_BUTTON = (By.XPATH, ".//div/button/span[text()='Книги']")
BU_RADIO_BUTTON = (By.XPATH, ".//div[@class='radioUnput_inputActive__eC-HY']")
CITY_DROPDOWNMENU_BUTTON = (By.XPATH, ".//input[@name='city']/following-sibling::button")
EKB_CITY_BUTTON = (By.XPATH, ".//div/button/span[text()='Екатеринбург']")
DESCRIPTION_TEXTAREA = (By.XPATH, ".//textarea[@placeholder='Описание товара']")
PRICE_INPUT = (By.NAME, "price")
PUBLISH_BUTTON = (By.XPATH, ".//button[text()='Опубликовать']")

# Страница профиля
NEXT_PAGE_BUTTON_NOT_DISABLED = (By.XPATH, ".//button[@class='arrowButton arrowButton--right undefined' and not(@disabled)]")
CARD_DESCRIPTION_BY_NAME_XPATH = ".//div[@class='card']/div[@class='description']/div[@class='about']/h2[text()='{}']"