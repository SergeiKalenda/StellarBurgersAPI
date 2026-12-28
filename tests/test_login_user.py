"""Тесты ручки логина пользователя."""

import allure

from utils.generators import make_email, make_user_payload


@allure.epic("Stellar Burgers API")
@allure.feature("Логин пользователя")
class TestLoginUser:
    @allure.story("Успешный логин")
    @allure.title("POST /auth/login: вход под существующим пользователем")
    def test_login_existing_user(self, api):
        payload = make_user_payload()
        api.register_user(payload)
        response = api.login_user(
            {"email": payload["email"], "password": payload["password"]}
        )
        body = response.json()

        assert response.status_code == 200
        assert body.get("success") is True
        assert body.get("user") == {
            "email": payload["email"],
            "name": payload["name"],
        }
        assert isinstance(body.get("accessToken"), str)
        assert isinstance(body.get("refreshToken"), str)

    @allure.story("Неверные учётные данные")
    @allure.title("POST /auth/login: неверный логин и пароль")
    def test_login_with_wrong_credentials(self, api):
        payload = make_user_payload()
        api.register_user(payload)
        response = api.login_user(
            {
                "email": make_email("unknown"),
                "password": "WrongPassword123!",
            }
        )

        assert response.status_code == 401
        assert response.json() == {
            "success": False,
            "message": "email or password are incorrect",
        }
