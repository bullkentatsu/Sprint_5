import uuid

from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    MainPageLocators,
    AuthLocators,
    RegistrationLocators,
    ProfilePageLocators,
)

BASE_URL = "https://qa-desk.stand.praktikum-services.ru/"


class TestUserRegistration:
    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get(BASE_URL)
        self.driver.delete_all_cookies()
        self.driver.get(BASE_URL)
        self.wait = WebDriverWait(self.driver, 10)

    def teardown_method(self):
        self.driver.quit()

    def test_successful_registration(self):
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

        logout_button = wait.until(
            EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON)
        )

        assert logout_button.is_displayed()

    def test_registration_with_invalid_email_mask(self):
        driver = self.driver
        wait = self.wait

        invalid_email = "not_an_email"

        driver.find_element(*MainPageLocators.LOGIN_REG_BUTTON).click()
        driver.find_element(*AuthLocators.NO_ACCOUNT_BUTTON).click()

        driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(invalid_email)
        driver.find_element(*RegistrationLocators.CREATE_ACCOUNT_BUTTON).click()

        email_error = wait.until(
            EC.visibility_of_element_located(RegistrationLocators.EMAIL_ERROR_MESSAGE)
        )

        email_field_error = driver.find_element(*RegistrationLocators.EMAIL_FIELD_ERROR)
        password_field_error = driver.find_element(
            *RegistrationLocators.PASSWORD_FIELD_ERROR
        )
        password_repeat_field_error = driver.find_element(
            *RegistrationLocators.PASSWORD_REPEAT_FIELD_ERROR
        )

        assert email_error.text == "Ошибка"
        assert email_field_error.is_displayed()
        assert password_field_error.is_displayed()
        assert password_repeat_field_error.is_displayed()

    def test_registration_existing_user(self):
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

        driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()
        wait.until(
            EC.visibility_of_element_located(MainPageLocators.LOGIN_REG_BUTTON)
        )

        driver.find_element(*MainPageLocators.LOGIN_REG_BUTTON).click()
        driver.find_element(*AuthLocators.NO_ACCOUNT_BUTTON).click()

        driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegistrationLocators.PASSWORD_REPEAT_INPUT).send_keys(
            password
        )
        driver.find_element(*RegistrationLocators.CREATE_ACCOUNT_BUTTON).click()

        email_error = wait.until(
            EC.visibility_of_element_located(RegistrationLocators.EMAIL_ERROR_MESSAGE)
        )

        email_field_error = driver.find_element(*RegistrationLocators.EMAIL_FIELD_ERROR)
        password_field_error = driver.find_element(
            *RegistrationLocators.PASSWORD_FIELD_ERROR
        )
        password_repeat_field_error = driver.find_element(
            *RegistrationLocators.PASSWORD_REPEAT_FIELD_ERROR
        )

        assert email_error.text == "Ошибка"
        assert email_field_error.is_displayed()
        assert password_field_error.is_displayed()
        assert password_repeat_field_error.is_displayed()
