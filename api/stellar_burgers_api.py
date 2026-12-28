"""Методы взаимодействия с ручками API Stellar Burgers."""

import allure

from api.base_api import BaseApi


class StellarBurgersApi(BaseApi):
    @allure.step("POST /auth/register — зарегистрировать пользователя")
    def register_user(self, payload):
        return self._request("POST", "/auth/register", json=payload)

    @allure.step("POST /auth/login — войти под пользователем")
    def login_user(self, payload):
        return self._request("POST", "/auth/login", json=payload)

    @allure.step("PATCH /auth/user — изменить данные пользователя")
    def update_user(self, payload, access_token=None):
        headers = (
            {"Authorization": access_token}
            if access_token is not None
            else None
        )
        return self._request(
            "PATCH", "/auth/user", json=payload, headers=headers
        )

    @allure.step("GET /auth/user — получить данные пользователя")
    def get_user(self, access_token=None):
        headers = (
            {"Authorization": access_token}
            if access_token is not None
            else None
        )
        return self._request("GET", "/auth/user", headers=headers)

    @allure.step("GET /ingredients — получить ингредиенты")
    def get_ingredients(self):
        return self._request("GET", "/ingredients")

    @allure.step("POST /orders — создать заказ")
    def create_order(self, payload, access_token=None):
        headers = (
            {"Authorization": access_token}
            if access_token is not None
            else None
        )
        return self._request("POST", "/orders", json=payload, headers=headers)

    @allure.step("GET /orders — получить заказы пользователя")
    def get_orders(self, access_token=None):
        headers = (
            {"Authorization": access_token}
            if access_token is not None
            else None
        )
        return self._request("GET", "/orders", headers=headers)

    @allure.step("Зарегистрировать пользователя и получить accessToken")
    def register_and_get_token(self, payload):
        response = self.register_user(payload)
        return response.json().get("accessToken")
