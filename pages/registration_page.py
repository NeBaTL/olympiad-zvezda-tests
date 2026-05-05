from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class RegistrationPage(BasePage):
    """Страница регистрации участника"""

    # Локаторы всех полей формы
    LAST_NAME = (By.NAME, "last_name")
    FIRST_NAME = (By.NAME, "first_name")
    PATRONYMIC = (By.NAME, "patronymic")
    COUNTRY = (By.NAME, "country")
    RU_SUBJECT = (By.NAME, "ru_subject")
    CITY_TYPE = (By.NAME, "city_type")
    CITY = (By.NAME, "city")
    EDU_ORG = (By.NAME, "edu_org")
    EDU_CLASS = (By.NAME, "edu_class")
    BIRTH_DATE = (By.NAME, "date")
    PHONE = (By.ID, "phone")
    EMAIL = (By.ID, "email")
    EMAIL_APPROVE_BTN = (By.ID, "email-approve")
    EMAIL_CODE = (By.NAME, "email_code")
    AGREEMENT_FILE = (By.ID, "agreement")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    # Успешное сообщение
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".alert-success")

    def __init__(self, driver):
        super().__init__(driver, url="https://zvportal.susu.ru/wp/")

    def open(self):
        self.driver.get(self.url)
        return self

    def fill_last_name(self, text: str):
        self.fill(self.LAST_NAME, text)
        return self

    def fill_first_name(self, text: str):
        self.fill(self.FIRST_NAME, text)
        return self

    def fill_patronymic(self, text: str):
        self.fill(self.PATRONYMIC, text)
        return self

    def select_country(self, value: str = "RU"):
        self.select_option(self.COUNTRY, value)
        return self

    def select_ru_subject(self, text: str):
        self.fill(self.RU_SUBJECT, text)
        return self

    def select_city_type(self, city_type: str = "city"):
        self.select_option(self.CITY_TYPE, city_type)
        return self

    def fill_city(self, city: str):
        self.fill(self.CITY, city)
        return self

    def select_edu_class(self, class_num: str):
        self.select_option(self.EDU_CLASS, class_num)
        return self

    def fill_birth_date(self, date: str):
        self.fill(self.BIRTH_DATE, date)
        return self

    def fill_phone(self, phone: str):
        self.fill(self.PHONE, phone)
        return self

    def fill_email(self, email: str):
        self.fill(self.EMAIL, email)
        return self

    def click_email_approve(self):
        self.click(self.EMAIL_APPROVE_BTN)
        return self

    def fill_email_code(self, code: str):
        self.fill(self.EMAIL_CODE, code)
        return self

    def upload_agreement(self, file_path: str):
        self.fill(self.AGREEMENT_FILE, file_path)
        return self

    def submit(self):
        self.click(self.SUBMIT_BTN)
        return self

    def is_success(self) -> bool:
        try:
            self.wait_for_element(self.SUCCESS_MESSAGE)
            return True
        except:
            return False