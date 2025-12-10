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


class TestUserLogout:
    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get(BASE_URL)
        self.driver.delete_all_cookies()
        self.driver.get(BASE_URL)
        self.wait = WebDriverWait(self.driver, 10)

    def teardown_method(self):
        self.driver.quit()

    def test_successful_logout(self):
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

        login_reg_button = wait.until(
            EC.visibility_of_element_located(MainPageLocators.LOGIN_REG_BUTTON)
        )

        logout_buttons = driver.find_elements(*ProfilePageLocators.LOGOUT_BUTTON)

        assert login_reg_button.is_displayed()
        assert len(logout_buttons) == 0
