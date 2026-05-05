import pytest
import os
import tempfile
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.registration_page import RegistrationPage


def generate_test_phone(suffix: str = "00") -> str:
    """Генерирует тестовый телефон с суффиксом (00, 01, 30)"""
    return f"898230577{suffix}"


def generate_test_email() -> str:
    import time
    return f"test_{int(time.time())}@example.com"


class TestRegistrationForm:

    def test_all_fields_exist(self, driver):
        """Проверяет, что все поля формы присутствуют на странице"""
        reg_page = RegistrationPage(driver)
        reg_page.open()

        # Проверяем наличие всех полей
        fields = [
            ("Фамилия", reg_page.LAST_NAME),
            ("Имя", reg_page.FIRST_NAME),
            ("Отчество", reg_page.PATRONYMIC),
            ("Страна", reg_page.COUNTRY),
            ("Субъект РФ", reg_page.RU_SUBJECT),
            ("Тип населенного пункта", reg_page.CITY_TYPE),
            ("Город", reg_page.CITY),
            ("Класс", reg_page.EDU_CLASS),
            ("Дата рождения", reg_page.BIRTH_DATE),
            ("Телефон", reg_page.PHONE),
            ("Email", reg_page.EMAIL),
            ("Кнопка подтверждения email", reg_page.EMAIL_APPROVE_BTN),
            ("Файл согласия", reg_page.AGREEMENT_FILE),
            ("Кнопка отправки", reg_page.SUBMIT_BTN),
        ]

        for name, locator in fields:
            element = driver.find_element(*locator)
            assert element.is_displayed(), f"Поле '{name}' не отображается"
            print(f"✅ Поле '{name}' присутствует")

    def test_fill_last_name(self, driver):
        """Заполнение поля Фамилия"""
        reg_page = RegistrationPage(driver)
        reg_page.open()
        test_value = "Тестов"
        reg_page.fill_last_name(test_value)

        value = driver.find_element(*reg_page.LAST_NAME).get_attribute("value")
        assert value == test_value
        print(f"✅ Фамилия заполнена: {value}")

    def test_fill_first_name(self, driver):
        """Заполнение поля Имя"""
        reg_page = RegistrationPage(driver)
        reg_page.open()
        test_value = "Пользователь"
        reg_page.fill_first_name(test_value)

        value = driver.find_element(*reg_page.FIRST_NAME).get_attribute("value")
        assert value == test_value
        print(f"✅ Имя заполнено: {value}")

    def test_fill_patronymic(self, driver):
        """Заполнение поля Отчество"""
        reg_page = RegistrationPage(driver)
        reg_page.open()
        test_value = "Тестович"
        reg_page.fill_patronymic(test_value)

        value = driver.find_element(*reg_page.PATRONYMIC).get_attribute("value")
        assert value == test_value
        print(f"✅ Отчество заполнено: {value}")

    def test_select_country_russia(self, driver):
        """Выбор страны Россия (по умолчанию)"""
        reg_page = RegistrationPage(driver)
        reg_page.open()

        # Проверяем, что Россия выбрана по умолчанию
        country_select = driver.find_element(*reg_page.COUNTRY)
        selected_option = driver.find_element(By.CSS_SELECTOR, "option[selected]")
        assert "Россия" in selected_option.text
        print(f"✅ Страна: {selected_option.text}")

    def test_fill_city_type_city(self, driver):
        """Выбор типа населенного пункта: Городской"""
        from selenium.webdriver.support.ui import Select

        reg_page = RegistrationPage(driver)
        reg_page.open()

        select = Select(driver.find_element(*reg_page.CITY_TYPE))
        select.select_by_value("city")

        selected = select.first_selected_option.get_attribute("value")
        assert selected == "city"
        print("✅ Тип населенного пункта: Городской")

    def test_fill_city_type_village(self, driver):
        """Выбор типа населенного пункта: Сельский"""
        from selenium.webdriver.support.ui import Select

        reg_page = RegistrationPage(driver)
        reg_page.open()

        select = Select(driver.find_element(*reg_page.CITY_TYPE))
        select.select_by_value("village")

        selected = select.first_selected_option.get_attribute("value")
        assert selected == "village"
        print("✅ Тип населенного пункта: Сельский")

    def test_fill_city(self, driver):
        """Заполнение названия населенного пункта"""
        reg_page = RegistrationPage(driver)
        reg_page.open()
        test_value = "Челябинск"
        reg_page.fill_city(test_value)

        value = driver.find_element(*reg_page.CITY).get_attribute("value")
        assert value == test_value
        print(f"✅ Город заполнен: {value}")

    def test_select_edu_class_7(self, driver):
        """Выбор 7 класса"""
        from selenium.webdriver.support.ui import Select

        reg_page = RegistrationPage(driver)
        reg_page.open()

        select = Select(driver.find_element(*reg_page.EDU_CLASS))
        select.select_by_value("7")

        selected = select.first_selected_option.get_attribute("value")
        assert selected == "7"
        print("✅ Выбран 7 класс")

    def test_select_edu_class_10(self, driver):
        """Выбор 10 класса"""
        from selenium.webdriver.support.ui import Select

        reg_page = RegistrationPage(driver)
        reg_page.open()

        select = Select(driver.find_element(*reg_page.EDU_CLASS))
        select.select_by_value("10")

        selected = select.first_selected_option.get_attribute("value")
        assert selected == "10"
        print("✅ Выбран 10 класс")

    def test_fill_birth_date(self, driver):
        """Заполнение даты рождения"""
        reg_page = RegistrationPage(driver)
        reg_page.open()
        test_value = "01.01.2010"
        reg_page.fill_birth_date(test_value)

        value = driver.find_element(*reg_page.BIRTH_DATE).get_attribute("value")
        assert value == test_value
        print(f"✅ Дата рождения: {value}")

    def test_fill_phone_00(self, driver):
        """Заполнение телефона с суффиксом 00 (мгновенный вход)"""
        reg_page = RegistrationPage(driver)
        reg_page.open()
        phone = generate_test_phone("00")
        reg_page.fill_phone(phone)

        value = driver.find_element(*reg_page.PHONE).get_attribute("value")
        assert value == phone
        print(f"✅ Телефон заполнен: {phone}")

    def test_fill_phone_01(self, driver):
        """Заполнение телефона с суффиксом 01 (через 3 секунды)"""
        reg_page = RegistrationPage(driver)
        reg_page.open()
        phone = generate_test_phone("01")
        reg_page.fill_phone(phone)

        value = driver.find_element(*reg_page.PHONE).get_attribute("value")
        assert value == phone
        print(f"✅ Телефон заполнен: {phone}")

    def test_fill_email(self, driver):
        """Заполнение email"""
        reg_page = RegistrationPage(driver)
        reg_page.open()
        email = generate_test_email()
        reg_page.fill_email(email)

        value = driver.find_element(*reg_page.EMAIL).get_attribute("value")
        assert value == email
        print(f"✅ Email заполнен: {email}")

    def test_blank_form_has_required_fields(self, driver):
        """Проверяет, что обязательные поля имеют атрибут required"""
        reg_page = RegistrationPage(driver)
        reg_page.open()

        required_fields = [
            "last_name", "first_name", "patronymic", "country",
            "ru_subject", "city_type", "city", "edu_class", "date"
        ]

        for field_name in required_fields:
            element = driver.find_element(By.NAME, field_name)
            is_required = element.get_attribute("required") is not None
            assert is_required, f"Поле '{field_name}' не является обязательным"

        print(f"✅ Проверено {len(required_fields)} обязательных полей")