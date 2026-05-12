from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProfilePage:
    URL = "https://zvportal.susu.ru/wp/"

    # Локаторы формы анкеты
    LAST_NAME = (By.NAME, "last_name")
    FIRST_NAME = (By.NAME, "first_name")
    PATRONYMIC = (By.NAME, "patronymic")
    CITY_TYPE = (By.NAME, "city_type")
    CITY = (By.NAME, "city")
    EDU_CLASS = (By.NAME, "edu_class")
    BIRTH_DATE = (By.NAME, "date")
    PHONE = (By.NAME, "phone")
    EMAIL = (By.NAME, "email")
    SNILS = (By.CSS_SELECTOR, "input[name^='insurance']")
    AGREEMENT = (By.ID, "agreement")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FORM_TITLE = (By.TAG_NAME, "h1")

    # Сообщение об успехе
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".alert-success, .success-message")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_open(self) -> bool:
        """Проверяет, что форма анкеты загружена"""
        try:
            self.wait.until(EC.presence_of_element_located(self.FORM_TITLE))
            return True
        except:
            return False

    def fill_last_name(self, text: str):
        self.wait.until(EC.presence_of_element_located(self.LAST_NAME)).send_keys(text)
        return self

    def fill_first_name(self, text: str):
        self.wait.until(EC.presence_of_element_located(self.FIRST_NAME)).send_keys(text)
        return self

    def fill_patronymic(self, text: str):
        self.wait.until(EC.presence_of_element_located(self.PATRONYMIC)).send_keys(text)
        return self

    def select_city_type(self, value: str = "city"):
        select = self.wait.until(EC.presence_of_element_located(self.CITY_TYPE))
        select.click()
        self.driver.find_element(By.XPATH, f"//option[@value='{value}']").click()
        return self

    def fill_city(self, city: str):
        self.wait.until(EC.presence_of_element_located(self.CITY)).send_keys(city)
        return self

    def select_class(self, class_num: str):
        select = self.wait.until(EC.presence_of_element_located(self.EDU_CLASS))
        select.click()
        self.driver.find_element(By.XPATH, f"//option[@value='{class_num}']").click()
        return self

    def fill_birth_date(self, date: str):
        self.wait.until(EC.presence_of_element_located(self.BIRTH_DATE)).send_keys(date)
        return self

    def fill_phone(self, phone: str):
        field = self.wait.until(EC.presence_of_element_located(self.PHONE))
        field.clear()
        field.send_keys(phone)
        return self

    def fill_email(self, email: str):
        field = self.wait.until(EC.presence_of_element_located(self.EMAIL))
        field.clear()
        field.send_keys(email)
        return self

    def fill_snils(self, snils: str):
        """snils — строка из 11 цифр"""
        inputs = self.driver.find_elements(*self.SNILS)
        for i, digit in enumerate(snils[:11]):
            if i < len(inputs):
                inputs[i].send_keys(digit)
        return self

    def upload_agreement(self, file_path: str):
        self.wait.until(EC.presence_of_element_located(self.AGREEMENT)).send_keys(file_path)
        return self

    def submit(self):
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON)).click()
        return self

    def is_success(self) -> bool:
        try:
            self.wait.until(EC.presence_of_element_located(self.SUCCESS_MESSAGE))
            return True
        except:
            return False