import allure

from methods import Methods


class TestOrder:

    @allure.story("Создание заказа")
    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients(self, auth_token, ingredient_ids):
        cm = Methods()
        status, resp = cm.create_order(ingredient_ids, token=auth_token)
        assert status == 200 and resp["success"] is True and "order" in resp

    @allure.story("Создание заказа")
    @allure.title("Создание заказа без авторизации, но с ингредиентами")
    def test_create_order_without_auth_with_ingredients(self, ingredient_ids):
        cm = Methods()
        status, resp = cm.create_order(ingredient_ids)
        assert status == 200 and resp["success"] is True and "order" in resp

    @allure.story("Создание заказа")
    @allure.title("Создание заказа с авторизацией, но без ингредиентов")
    def test_create_order_with_auth_without_ingredients(self, auth_token):
        cm = Methods()
        status, resp = cm.create_order([], token=auth_token)
        assert status == 400 and resp["message"] == "Ingredient ids must be provided"

    @allure.story("Создание заказа")
    @allure.title("Создание заказа без авторизации и без ингредиентов")
    def test_create_order_without_auth_without_ingredients(self):
        cm = Methods()
        status, resp = cm.create_order([])
        assert status == 400 and resp["message"] == "Ingredient ids must be provided"

    @allure.story("Создание заказа")
    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_wrong_ingredient_hash(self, auth_token):
        cm = Methods()
        status, resp = cm.create_order(["wronghashid"], token=auth_token)
        assert status == 500
