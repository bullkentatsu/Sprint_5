import uuid

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    MainPageLocators,
    AuthLocators,
    RegistrationLocators,
    ProfilePageLocators,
    CreateAdLocators,
    ModalLocators,
)

BASE_URL = "https://qa-desk.stand.praktikum-services.ru/"


class TestCreateAd:
    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get(BASE_URL)
        self.driver.delete_all_cookies()
        self.driver.get(BASE_URL)
        self.wait = WebDriverWait(self.driver, 10)

    def teardown_method(self):
        self.driver.quit()

    def test_create_ad_unauthorized(self):
        driver = self.driver
        wait = self.wait

        driver.find_element(*MainPageLocators.POST_AD_BUTTON).click()

        modal_title = wait.until(
            EC.visibility_of_element_located(ModalLocators.AUTH_REQUIRED_TITLE)
        )

        assert modal_title.text == "Чтобы разместить объявление, авторизуйтесь"

    def test_create_ad_authorized(self):
        driver = self.driver
        wait = self.wait

        email = f"test_user_{uuid.uuid4().hex[:8]}@example.com"
        password = "ValidPassword123"

        driver.find_element(*MainPageLocators.LOGIN_REG_BUTTON).click()
        driver.find_element(*AuthLocators.NO_ACCOUNT_BUTTON).click()

        driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegistrationLocators.PASSWORD_REPEAT_INPUT).send_keys(
            password
        )
        driver.find_element(*RegistrationLocators.CREATE_ACCOUNT_BUTTON).click()

        wait.until(
            EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON)
        )

        ad_title = f"Тестовое объявление {uuid.uuid4().hex[:4]}"
        ad_description = "Описание тестового товара"
        ad_price = "11111"

        driver.find_element(*MainPageLocators.POST_AD_BUTTON).click()

        title_input = wait.until(
            EC.element_to_be_clickable(CreateAdLocators.TITLE_INPUT)
        )
        title_input.clear()
        title_input.send_keys(ad_title)

        description_input = wait.until(
            EC.visibility_of_element_located(CreateAdLocators.DESCRIPTION_INPUT)
        )
        driver.execute_script("arguments[0].scrollIntoView();", description_input)
        description_input.clear()
        description_input.send_keys(ad_description)

        price_input = wait.until(
            EC.visibility_of_element_located(CreateAdLocators.PRICE_INPUT)
        )
        price_input.clear()
        price_input.send_keys(ad_price)

        wait.until(
            EC.element_to_be_clickable(CreateAdLocators.CATEGORY_DROPDOWN)
        ).click()
        wait.until(
            EC.element_to_be_clickable(CreateAdLocators.CITY_DROPDOWN)
        ).click()

        wait.until(
            EC.element_to_be_clickable(CreateAdLocators.CONDITION_NEW_RADIO)
        ).click()

        publish_button = driver.find_element(*CreateAdLocators.PUBLISH_BUTTON)
        publish_button.click()

        wait.until(EC.staleness_of(publish_button))

        driver.execute_script("window.scrollTo(0, 0);")

        avatar = wait.until(
            EC.element_to_be_clickable(MainPageLocators.USER_AVATAR)
        )
        driver.execute_script("arguments[0].scrollIntoView();", avatar)
        avatar.click()

        my_ads_header = wait.until(
            EC.visibility_of_element_located(ProfilePageLocators.MY_ADS_BLOCK)
        )
        driver.execute_script("arguments[0].scrollIntoView();", my_ads_header)

        ad_titles_elements = wait.until(
            EC.presence_of_all_elements_located(ProfilePageLocators.MY_ADS_TITLES)
        )
        ad_titles = [el.text for el in ad_titles_elements]

        assert ad_title in ad_titles
