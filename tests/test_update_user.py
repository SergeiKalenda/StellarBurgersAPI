"""Тесты ручки изменения данных пользователя."""

import allure
import pytest

from test_data import UNAUTHORIZED_UPDATE_FIELDS
from utils.generators import make_email, make_user_payload


@allure.epic("Stellar Burgers API")
@allure.feature("Изменение данных пользователя")
class TestUpdateUser:
    @allure.story("Изменение данных с авторизацией")
    @allure.title("PATCH /auth/user: изменить email с авторизацией")
    def test_update_email_with_authorization(self, api):
        payload = make_user_payload()
        token = api.register_and_get_token(payload)
        new_email = make_email("updated")
        response = api.update_user({"email": new_email}, token)

        assert response.status_code == 200
        assert response.json() == {
            "success": True,
            "user": {"email": new_email, "name": payload["name"]},
        }

    @allure.story("Изменение данных с авторизацией")
    @allure.title("PATCH /auth/user: изменить name с авторизацией")
    def test_update_name_with_authorization(self, api):
        payload = make_user_payload()
        token = api.register_and_get_token(payload)
        new_name = "Изменённое имя"
        response = api.update_user({"name": new_name}, token)

        assert response.status_code == 200
        assert response.json() == {
            "success": True,
            "user": {"email": payload["email"], "name": new_name},
        }

    @allure.story("Изменение данных с авторизацией")
    @allure.title("PATCH /auth/user: изменить password с авторизацией")
    def test_update_password_with_authorization(self, api):
        payload = make_user_payload()
        token = api.register_and_get_token(payload)
        response = api.update_user({"password": "NewPassword456!"}, token)

        assert response.status_code == 200
        assert response.json() == {
            "success": True,
            "user": {"email": payload["email"], "name": payload["name"]},
        }

    @allure.story("Изменение данных без авторизации")
    @allure.title("PATCH /auth/user: изменить поле {field} без авторизации")
    @pytest.mark.parametrize("field", UNAUTHORIZED_UPDATE_FIELDS)
    def test_update_user_without_authorization(self, api, field):
        new_values = {
            "email": make_email("unauthorized"),
            "name": "Без авторизации",
            "password": "NewPassword456!",
        }
        response = api.update_user({field: new_values[field]})

        assert response.status_code == 401
        assert response.json() == {
            "success": False,
            "message": "You should be authorised",
        }
