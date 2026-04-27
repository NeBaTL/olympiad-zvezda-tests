from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Базовый класс для всех страниц"""

    def __init__(self, driver: WebDriver, url: str = ""):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        """Открывает страницу"""
        self.driver.get(self.url)
        return self

    def wait_for_element(self, locator: tuple):
        """Ожидает появление элемента"""
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator: tuple):
        """Клик по элементу"""
        self.wait_for_element(locator).click()

    def fill(self, locator: tuple, text: str):
        """Заполняет поле ввода"""
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        """Получает текст элемента"""
        return self.wait_for_element(locator).text