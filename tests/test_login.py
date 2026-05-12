from pages.login_page import LoginPage


class TestLogin:

    def test_phone_login_button_exists(self, driver):
        """Проверяет, что кнопка логина по телефону существует и кликабельна"""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_phone_tab()
        login_page.enter_phone("89823057700")
        login_page.click_login()

        # Просто проверяем, что кнопка нажалась (нет ошибки)
        print("\n✅ Кнопка 'Войти' нажата, форма отправлена")

    def test_email_tab_exists(self, driver):
        """Проверяет существование вкладки Email"""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_email_tab()
        login_page.enter_email("test@example.com")
        login_page.click_login()

        print("\n✅ Вкладка Email работает")