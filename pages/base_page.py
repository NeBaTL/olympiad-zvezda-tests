from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


class BasePage:
    """Базовый класс для всех страниц"""

    def __init__(self, driver: WebDriver, url: str = ""):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.url)
        return self

    def wait_for_element(self, locator: tuple):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator: tuple):
        self.wait_for_element(locator).click()

    def fill(self, locator: tuple, text: str):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def select_option(self, locator: tuple, value: str):
        element = self.wait_for_element(locator)
        select = Select(element)
        select.select_by_value(value)
        return self