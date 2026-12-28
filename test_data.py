"""Параметризованные данные для API-тестов."""

import pytest


REGISTER_REQUIRED_FIELDS = [
    pytest.param("email", id="without-email"),
    pytest.param("password", id="without-password"),
    pytest.param("name", id="without-name"),
]

UNAUTHORIZED_UPDATE_FIELDS = [
    pytest.param("email", id="email"),
    pytest.param("name", id="name"),
    pytest.param("password", id="password"),
]
