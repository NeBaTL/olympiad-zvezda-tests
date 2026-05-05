from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class RegistrationPage(BasePage):
    """Страница авторизации/регистрации zvportal.susu.ru/wp"""

    # Локаторы
    TAB_PHONE = (By.XPATH, "//button[contains(text(), 'Телефон')]")
    TAB_EMAIL = (By.XPATH, "//button[contains(text(), 'E-mail')]")
    PHONE_INPUT = (By.ID, "phone")
    EMAIL_INPUT = (By.ID, "email")
    CODE_INPUT = (By.ID, "code")
    SUBMIT_BUTTON = (By.XPATH, "//button[contains(text(), 'Отправить')]")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".alert-success")

    # Статус авторизации
    USER_MENU = (By.XPATH, "//a[contains(text(), 'Учетная запись')]")

    def __init__(self, driver):
        super().__init__(driver, url="https://zvportal.susu.ru/wp/")

    def open(self):
        self.driver.get(self.url)
        return self

    def choose_phone_tab(self):
        """Переключается на вкладку 'Телефон' и ждёт появления поля"""
        try:
            tab = self.wait.until(EC.element_to_be_clickable(self.TAB_PHONE))
            tab.click()
            # Ждём, пока поле телефона станет видимым
            self.wait.until(EC.visibility_of_element_located(self.PHONE_INPUT))
        except Exception as e:
            print(f"Ошибка при выборе вкладки Телефон: {e}")
        return self

    def choose_email_tab(self):
        """Переключается на вкладку 'E-mail' и ждёт появления поля"""
        try:
            tab = self.wait.until(EC.element_to_be_clickable(self.TAB_EMAIL))
            tab.click()
            # Ждём, пока поле email станет видимым
            self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        except Exception as e:
            print(f"Ошибка при выборе вкладки Email: {e}")
        return self

    def fill_phone(self, phone: str):
        """Заполняет поле телефона"""
        element = self.wait.until(EC.element_to_be_clickable(self.PHONE_INPUT))
        element.clear()
        element.send_keys(phone)
        return self

    def fill_email(self, email: str):
        """Заполняет поле email"""
        element = self.wait.until(EC.element_to_be_clickable(self.EMAIL_INPUT))
        element.clear()
        element.send_keys(email)
        return self

    def fill_code(self, code: str):
        """Заполняет поле кода подтверждения"""
        element = self.wait.until(EC.visibility_of_element_located(self.CODE_INPUT))
        element.clear()
        element.send_keys(code)
        return self

    def submit(self):
        """Нажимает кнопку отправки"""
        btn = self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON))
        btn.click()
        return self

    def is_logged_in(self) -> bool:
        """Проверяет, что пользователь авторизован (есть меню 'Учетная запись')"""
        try:
            self.wait.until(EC.visibility_of_element_located(self.USER_MENU))
            return True
        except:
            return False

    def get_page_title(self) -> str:
        return self.driver.title