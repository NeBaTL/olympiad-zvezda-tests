import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager


@pytest.fixture
def driver():
    """Открывает браузер и авторизуется с телефоном 00"""
    service = Service(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service)
    driver.maximize_window()

    # Авторизация
    driver.get("https://zvportal.susu.ru/wp/")

    # Выбираем вкладку Телефон
    phone_tab = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Телефон')]"))
    )
    phone_tab.click()

    # Вводим телефон с 00
    phone_input = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "phone"))
    )
    phone_input.clear()
    phone_input.send_keys("8982000000")

    # Отправляем
    submit_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Отправить')]")
    submit_btn.click()

    # Ждём, пока авторизация пройдёт (появится меню "Учетная запись")
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//a[contains(text(), 'Учетная запись')]"))
    )

    yield driver
    driver.quit()