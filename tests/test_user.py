import allure
import pytest

import helpers
from methods import Methods


class TestUser:

    @allure.story("Создание пользователя")
    @allure.title("Успешное создание пользователя")
    def test_create_user(self):
        cm = Methods()
        data = helpers.generate_user_data()
        response = cm.create_user(data)
        assert response[0] == 200 and response[1]["user"]["email"] == data["email"]

    @allure.story("Создание пользователя")
    @allure.title("Ошибка при создании дублирующегося пользователя")
    def test_create_duplicate_user(self):
        cm = Methods()
        data = helpers.generate_user_data()
        cm.create_user(data)
        response = cm.create_user(data)
        assert response[0] == 403 and response[1]["message"] == "User already exists"

    @allure.story("Создание пользователя")
    @allure.title("Ошибка при отсутствии обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field_error(self, missing_field):
        data = helpers.generate_user_data()
        data.pop(missing_field)
        cm = Methods()
        response = cm.create_user(data)
        assert response[0] == 403 and response[1]["message"] == "Email, password and name are required fields"
