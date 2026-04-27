import pytest
from selenium.webdriver.common.by import By
import time
import random
from pages.registration_page import RegistrationPage


def unique_phone(suffix: str = "") -> str:
    """Генерирует телефон с заданным суффиксом"""
    base = "8920912897"
    if suffix:
        return base + suffix
    return base + "23"


def unique_email() -> str:
    return f"test_{int(time.time())}_{random.randint(0, 999)}@example.com"


class TestRegistration:

    def test_page_accessible(self, driver):
        """Базовый тест: страница открывается"""
        reg_page = RegistrationPage(driver)
        reg_page.open()

        assert "Звезда" in reg_page.get_page_title() or "олимпиада" in reg_page.get_page_title().lower()
        print(f"\n✅ Страница загружена: {reg_page.get_page_title()}")

    def test_phone_tab_and_field(self, driver):
        """Тест: переключение на вкладку Телефон и проверка поля"""
        reg_page = RegistrationPage(driver)
        reg_page.open()
        reg_page.choose_phone_tab()

        # Проверяем, что поле телефона стало видимым
        phone_field = reg_page.wait.until(
            lambda d: d.find_element(By.ID, "phone").is_displayed()
        )
        assert phone_field is True
        print("\n✅ Вкладка Телефон работает, поле отображается")

    def test_email_tab_and_field(self, driver):
        """Тест: переключение на вкладку Email и проверка поля"""
        from selenium.webdriver.common.by import By

        reg_page = RegistrationPage(driver)
        reg_page.open()
        reg_page.choose_email_tab()

        # Проверяем, что поле email стало видимым
        email_field = reg_page.wait.until(
            lambda d: d.find_element(By.ID, "email").is_displayed()
        )
        assert email_field is True
        print("\n✅ Вкладка Email работает, поле отображается")

    def test_phone_input(self, driver):
        """Тест: ввод телефона"""
        reg_page = RegistrationPage(driver)
        reg_page.open()
        reg_page.choose_phone_tab()
        reg_page.fill_phone(unique_phone("00"))
        reg_page.submit()

        # Просто проверяем, что кнопка нажалась и страница не упала
        time.sleep(2)
        print("\n✅ Телефон введён, форма отправлена")