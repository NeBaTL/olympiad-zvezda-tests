from selenium.webdriver.common.by import By
from pages.registration_page import RegistrationPage


def generate_test_phone(suffix: str = "00") -> str:
    return f"898230577{suffix}"


def generate_test_email() -> str:
    import time
    return f"test_{int(time.time())}@example.com"


class TestRegistrationForm:

    def test_all_fields_exist(self, driver):
        reg_page = RegistrationPage(driver)
        reg_page.open()

        fields = [
            ("Фамилия", reg_page.LAST_NAME),
            ("Имя", reg_page.FIRST_NAME),
            ("Отчество", reg_page.PATRONYMIC),
            ("Город", reg_page.CITY),
            ("Дата рождения", reg_page.BIRTH_DATE),
            ("Телефон", reg_page.PHONE),
            ("Email", reg_page.EMAIL),
        ]

        for name, locator in fields:
            element = driver.find_element(*locator)
            assert element.is_displayed(), f"Поле '{name}' не отображается"
            print(f"✅ Поле '{name}' присутствует")

    def test_fill_last_name(self, driver):
        reg_page = RegistrationPage(driver)
        reg_page.open()
        reg_page.fill_last_name("Тестов")
        value = driver.find_element(*reg_page.LAST_NAME).get_attribute("value")
        assert value == "Тестов"
        print(f"✅ Фамилия заполнена: {value}")

    def test_fill_first_name(self, driver):
        reg_page = RegistrationPage(driver)
        reg_page.open()
        reg_page.fill_first_name("Пользователь")
        value = driver.find_element(*reg_page.FIRST_NAME).get_attribute("value")
        assert value == "Пользователь"
        print(f"✅ Имя заполнено: {value}")

    def test_fill_city(self, driver):
        reg_page = RegistrationPage(driver)
        reg_page.open()
        reg_page.fill_city("Челябинск")
        value = driver.find_element(*reg_page.CITY).get_attribute("value")
        assert value == "Челябинск"
        print(f"✅ Город заполнен: {value}")

    def test_fill_phone_00(self, driver):
        reg_page = RegistrationPage(driver)
        reg_page.open()
        phone = generate_test_phone("00")
        reg_page.fill_phone(phone)
        value = driver.find_element(*reg_page.PHONE).get_attribute("value")
        assert value == phone
        print(f"✅ Телефон заполнен: {value}")

    def test_fill_email(self, driver):
        reg_page = RegistrationPage(driver)
        reg_page.open()
        email = generate_test_email()
        reg_page.fill_email(email)
        value = driver.find_element(*reg_page.EMAIL).get_attribute("value")
        assert value == email
        print(f"✅ Email заполнен: {value}")