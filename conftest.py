"""Общие фикстуры проекта API-тестов Stellar Burgers."""

import pytest

from api.stellar_burgers_api import StellarBurgersApi


@pytest.fixture
def api():
    client = StellarBurgersApi()
    yield client
    client.close()
