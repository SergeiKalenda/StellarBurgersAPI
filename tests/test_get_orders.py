"""Тесты ручки получения заказов пользователя."""

import allure

from utils.generators import make_user_payload


@allure.epic("Stellar Burgers API")
@allure.feature("Получение заказов пользователя")
class TestGetOrders:
    @allure.story("Заказы авторизованного пользователя")
    @allure.title("GET /orders: получить заказы авторизованного пользователя")
    def test_get_orders_authorized(self, api):
        token = api.register_and_get_token(make_user_payload())
        ingredients = api.get_ingredients().json()["data"]
        ingredient_ids = [item["_id"] for item in ingredients[:2]]
        order_response = api.create_order(
            {"ingredients": ingredient_ids}, access_token=token
        )
        created_number = order_response.json()["order"]["number"]
        response = api.get_orders(access_token=token)
        body = response.json()

        assert response.status_code == 200
        assert body.get("success") is True
        assert isinstance(body.get("orders"), list)
        order_numbers = [order.get("number") for order in body["orders"]]
        assert created_number in order_numbers
        assert isinstance(body.get("total"), int)
        assert isinstance(body.get("totalToday"), int)

    @allure.story("Заказы неавторизованного пользователя")
    @allure.title("GET /orders: запрос без авторизации")
    def test_get_orders_unauthorized(self, api):
        response = api.get_orders()

        assert response.status_code == 401
        assert response.json() == {
            "success": False,
            "message": "You should be authorised",
        }
