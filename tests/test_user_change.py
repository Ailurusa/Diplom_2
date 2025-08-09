import allure
import pytest

from helpers import generate_user_data
from methods import Methods


class TestUserChange:

    @allure.story("Изменение данных пользователя")
    @allure.title("Изменение email с авторизацией")
    def test_update_user_email_with_auth(self, temp_user, auth_token):
        cm = Methods()
        new_email = generate_user_data()["email"]
        data = {"email": new_email}
        status, resp = cm.update_user(auth_token, data)
        assert status == 200 and resp["user"]["email"] == new_email

    @allure.story("Изменение данных пользователя")
    @allure.title("Изменение имени с авторизацией")
    def test_update_user_name_with_auth(self, temp_user, auth_token):
        cm = Methods()
        new_name = generate_user_data()["name"]
        data = {"name": new_name}
        status, resp = cm.update_user(auth_token, data)
        assert status == 200 and resp["user"]["name"] == new_name

    @allure.story("Изменение данных пользователя")
    @allure.title("Изменение пароля с авторизацией")
    def test_update_user_password_with_auth(self, temp_user, auth_token):
        cm = Methods()
        new_password = generate_user_data()["password"]
        data = {"password": new_password}
        status, resp = cm.update_user(auth_token, data)
        assert status == 200

    @allure.story("Изменение данных пользователя")
    @allure.title("Изменение данных без авторизации")
    @pytest.mark.parametrize("data,field", [
        ({"email": "changed@email.com"}, "email"),
        ({"name": "ChangedName"}, "name"),
        ({"password": "changedpass"}, "password"),
    ])
    def test_update_user_without_auth(self, data, field):
        cm = Methods()
        status, resp = cm.update_user(token="", data=data)
        assert status == 401 and resp["message"] == "You should be authorised"
