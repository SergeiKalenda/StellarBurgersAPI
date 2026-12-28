"""Тесты ручки создания заказа."""

import allure

from utils.generators import make_user_payload


@allure.epic("Stellar Burgers API")
@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.story("Создание заказа с ингредиентами")
    @allure.title("POST /orders: заказ с ингредиентами с авторизацией")
    def test_create_order_with_ingredients_authorized(self, api):
        token = api.register_and_get_token(make_user_payload())
        ingredients = api.get_ingredients().json()["data"]
        ingredient_ids = [item["_id"] for item in ingredients[:2]]
        response = api.create_order(
            {"ingredients": ingredient_ids}, access_token=token
        )
        body = response.json()

        assert response.status_code == 200
        assert body.get("success") is True
        assert isinstance(body.get("name"), str)
        assert isinstance(body.get("order", {}).get("number"), int)

    @allure.story("Создание заказа с ингредиентами")
    @allure.title("POST /orders: заказ с ингредиентами без авторизации")
    def test_create_order_with_ingredients_unauthorized(self, api):
        ingredients = api.get_ingredients().json()["data"]
        ingredient_ids = [item["_id"] for item in ingredients[:2]]
        response = api.create_order({"ingredients": ingredient_ids})
        body = response.json()

        assert response.status_code == 200
        assert body.get("success") is True
        assert isinstance(body.get("name"), str)
        assert isinstance(body.get("order", {}).get("number"), int)

    @allure.story("Создание заказа без ингредиентов")
    @allure.title("POST /orders: заказ без ингредиентов с авторизацией")
    def test_create_order_without_ingredients_authorized(self, api):
        token = api.register_and_get_token(make_user_payload())
        response = api.create_order({"ingredients": []}, access_token=token)

        assert response.status_code == 400
        assert response.json() == {
            "success": False,
            "message": "Ingredient ids must be provided",
        }

    @allure.story("Создание заказа без ингредиентов")
    @allure.title("POST /orders: заказ без ингредиентов без авторизации")
    def test_create_order_without_ingredients_unauthorized(self, api):
        response = api.create_order({"ingredients": []})

        assert response.status_code == 400
        assert response.json() == {
            "success": False,
            "message": "Ingredient ids must be provided",
        }

    @allure.story("Неверный хеш ингредиента")
    @allure.title("POST /orders: заказ с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(self, api):
        token = api.register_and_get_token(make_user_payload())
        response = api.create_order(
            {"ingredients": ["invalid_ingredient_hash"]},
            access_token=token,
        )

        assert response.status_code == 500
        assert "Internal Server Error" in response.text
