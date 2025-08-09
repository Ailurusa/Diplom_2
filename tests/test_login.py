import allure
import pytest

from data import USER_DATA
from methods import Methods


class TestLogin:

    @allure.story("Логин пользователя")
    @allure.title("Успешная авторизация пользователя")
    def test_user_login_success(self, temp_user):
        cm = Methods()
        login_data = {
            "email": temp_user["email"],
            "password": temp_user["password"]
        }
        status, resp = cm.login_user(login_data)
        assert status == 200

    @allure.story("Логин пользователя")
    @allure.title("Ошибка пользователя с невалидными данными")
    @pytest.mark.parametrize("email, password, case_description", [
        ("wrong_email", USER_DATA["password"], "Неверный логин"),
        (USER_DATA["email"], "wrong_pass", "Неверный пароль"),
        ("nonexistent_user_12345", "any_password", "Несуществующий пользователь"),
    ])
    def test_user_login_wrong_login_or_password(self, email, password, case_description):
        cm = Methods()
        login_data = {
            "email": email,
            "password": password
        }
        status, data = cm.login_user(login_data)
        assert status == 401 and data['message'] == "email or password are incorrect"
