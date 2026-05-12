from pages.profile_page import ProfilePage


def generate_snils() -> str:
    """Генерирует 11-значный СНИЛС"""
    import random
    return "".join(str(random.randint(0, 9)) for _ in range(11))


class TestProfile:

    def test_profile_form_fields_exist(self, driver):
        """Проверяет, что все поля анкеты отображаются"""
        profile = ProfilePage(driver)

        # После авторизации страница уже должна показывать анкету
        driver.get("https://zvportal.susu.ru/wp/")

        assert profile.is_open(), "Форма анкеты не загрузилась"

        # Проверяем наличие полей
        profile.fill_last_name("Тестов")
        profile.fill_first_name("Пользователь")
        profile.fill_patronymic("Тестович")
        profile.fill_city("Челябинск")
        profile.fill_birth_date("01.01.2010")
        profile.fill_phone("89823057700")
        profile.fill_email("test@example.com")
        profile.fill_snils(generate_snils())

        print("\n✅ Все поля анкеты найдены и заполнены")

    def test_submit_button_exists(self, driver):
        """Проверяет наличие кнопки отправки"""
        profile = ProfilePage(driver)
        driver.get("https://zvportal.susu.ru/wp/")

        # Просто проверяем, что кнопка есть
        profile.submit()
        print("\n✅ Кнопка 'Отправить' нажата")