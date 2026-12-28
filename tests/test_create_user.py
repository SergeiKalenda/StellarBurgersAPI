"""Тесты ручки создания пользователя."""

import allure
import pytest

from test_data import REGISTER_REQUIRED_FIELDS
from utils.generators import make_email, make_user_payload


@allure.epic("Stellar Burgers API")
@allure.feature("Создание пользователя")
class TestCreateUser:
    @allure.story("Успешная регистрация")
    @allure.title("POST /auth/register: создать уникального пользователя")
    def test_create_unique_user(self, api):
        payload = make_user_payload()
        response = api.register_user(payload)
        body = response.json()

        assert response.status_code == 200
        assert body.get("success") is True
        assert body.get("user") == {
            "email": payload["email"],
            "name": payload["name"],
        }
        assert isinstance(body.get("accessToken"), str)
        assert isinstance(body.get("refreshToken"), str)

    @allure.story("Проверка уникальности")
    @allure.title("POST /auth/register: повторная регистрация пользователя")
    def test_create_duplicate_user(self, api):
        payload = make_user_payload()
        api.register_user(payload)
        response = api.register_user(payload)

        assert response.status_code == 403
        assert response.json() == {
            "success": False,
            "message": "User already exists",
        }

    @allure.story("Проверка обязательных полей")
    @allure.title("POST /auth/register: регистрация без поля {missing_field}")
    @pytest.mark.parametrize("missing_field", REGISTER_REQUIRED_FIELDS)
    def test_create_user_without_required_field(self, api, missing_field):
        payload = make_user_payload()
        payload.pop(missing_field)
        response = api.register_user(payload)

        assert response.status_code == 403
        assert response.json() == {
            "success": False,
            "message": "Email, password and name are required fields",
        }
