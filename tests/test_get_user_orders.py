import allure

from methods import Methods


class TestGetUserOrders:

    @allure.story("Получение заказов пользователя")
    @allure.title("Авторизованный пользователь может получить свои заказы")
    def test_get_user_orders_with_auth(self, auth_token):
        cm = Methods()
        status, resp = cm.get_user_orders(token=auth_token)
        assert status == 200 and resp["success"] is True and "orders" in resp

    @allure.story("Получение заказов пользователя")
    @allure.title("Неавторизованный пользователь не может получить свои заказы")
    def test_get_user_orders_without_auth(self):
        cm = Methods()
        status, resp = cm.get_user_orders()
        assert status == 401 and resp["success"] is False and resp["message"] == "You should be authorised"
