import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager


class TestOlympiadQuick:

    @pytest.fixture
    def driver(self):
        service = Service(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service)
        driver.maximize_window()
        yield driver
        driver.quit()
#
    def test_page_available(self, driver):
        driver.get("https://zvportal.susu.ru/wp/tests/")
        assert "Звезда" in driver.title or "олимпиада" in driver.title.lower()
        print("\n✅ Страница загружена")