from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://zvportal.susu.ru/wp/"

    # Локаторы
    PHONE_LABEL = (By.XPATH, "//label[contains(text(), 'Телефон')]")
    EMAIL_LABEL = (By.XPATH, "//label[contains(text(), 'E-mail')]")
    PHONE_INPUT = (By.ID, "phone")
    EMAIL_INPUT = (By.ID, "email")
    LOGIN_BUTTON = (By.ID, "loginSubmit")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)
        return self

    def click_phone_tab(self):
        self.wait.until(EC.element_to_be_clickable(self.PHONE_LABEL)).click()
        return self

    def click_email_tab(self):
        self.wait.until(EC.element_to_be_clickable(self.EMAIL_LABEL)).click()
        return self

    def enter_phone(self, phone: str):
        field = self.wait.until(EC.presence_of_element_located(self.PHONE_INPUT))
        field.clear()
        field.send_keys(phone)
        return self

    def enter_email(self, email: str):
        field = self.wait.until(EC.presence_of_element_located(self.EMAIL_INPUT))
        field.clear()
        field.send_keys(email)
        return self

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
        return self