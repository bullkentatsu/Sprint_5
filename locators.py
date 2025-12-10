from selenium.webdriver.common.by import By


class MainPageLocators:
    LOGIN_REG_BUTTON = (By.XPATH, "//button[contains(text(), 'Вход и регистрация')]")
    POST_AD_BUTTON = (By.XPATH, "//button[contains(text(), 'Разместить объявление')]")
    USER_NAME = (By.CSS_SELECTOR, "span.header_userName__iYT1u")
    USER_AVATAR = (By.CSS_SELECTOR, "button.circleSmall")


class AuthLocators:
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")
    HAS_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Есть аккаунт')]")


class RegistrationLocators:
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    PASSWORD_REPEAT_INPUT = (By.XPATH, "(//input[@type='password'])[2]")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")

    EMAIL_ERROR_MESSAGE = (By.XPATH, "//span[contains(text(), 'Ошибка')]")
    EMAIL_FIELD_ERROR = (
        By.XPATH,
        "//input[@name='email']/ancestor::div[contains(@class, 'inputError')]",
    )
    PASSWORD_FIELD_ERROR = (
        By.XPATH,
        "(//input[@type='password']/ancestor::div[contains(@class, 'inputError')])[1]",
    )
    PASSWORD_REPEAT_FIELD_ERROR = (
        By.XPATH,
        "(//input[@type='password']/ancestor::div[contains(@class, 'inputError')])[2]",
    )


class ProfilePageLocators:
    PROFILE_LINK = (By.CSS_SELECTOR, "button.circleSmall")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")
    MY_ADS_BLOCK = (By.XPATH, "//h1[@class='h1' and text()='Мои объявления']")
    MY_ADS_TITLES = (
        By.XPATH,
        "//h1[@class='h1' and text()='Мои объявления']"
        "/following::div[contains(@class,'card')]//h2",
    )


class CreateAdLocators:
    TITLE_INPUT = (By.NAME, "name")
    DESCRIPTION_INPUT = (By.XPATH, "//textarea[@placeholder='Описание товара']")
    PRICE_INPUT = (By.NAME, "price")
    CATEGORY_DROPDOWN = (By.NAME, "category")
    CITY_DROPDOWN = (By.NAME, "city")
    CONDITION_NEW_RADIO = (By.XPATH, "//label[contains(text(), 'Новый')]")
    CONDITION_USED_RADIO = (By.XPATH, "//label[contains(text(), 'Б/У')]")
    PUBLISH_BUTTON = (By.XPATH, "//button[contains(text(), 'Опубликовать')]")


class ModalLocators:
    AUTH_REQUIRED_TITLE = (
        By.XPATH,
        "//*[contains(text(), 'Чтобы разместить объявление, авторизуйтесь')]",
    )
    AUTH_REQUIRED_MODAL = (
        By.XPATH,
        "//*[contains(text(), 'Чтобы разместить объявление, авторизуйтесь')]/ancestor::div",
    )
