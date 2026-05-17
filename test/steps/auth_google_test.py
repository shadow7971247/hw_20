import allure

@allure.id("44329")
@allure.title("auth_google(клон)")
@allure.tag("web", "smoke")
@allure.label("owner", "allure8")
@allure.feature("auth")


def test_google_auth():
    with allure.step("Открываем главную страницу сайта"):
        pass
    with allure.step("Нажимаем кнопку Войти через Google"):
        pass
    with allure.step("В открывшемся окне авторизации Google вводим:"):
        with allure.step("Логин: example@gmail.com"):
            pass
    with allure.step("Нажимаем Далее"):
        pass
    with allure.step("Пароль: 123456789"):
        pass
    with allure.step("Нажимаем Далее"):
        pass
    with allure.step("Проверяем, что авторизация прошла успешно"):
        pass
    with allure.step("Проверяем, что данные профиля загрузились из Google:"):
        with allure.step("Имя: John Doe"):
            pass
    with allure.step("Email: example@gmail.com"):
        pass
    with allure.step("Проверяем, что кнопка Войти сменилась на аватар пользователя"):
        pass