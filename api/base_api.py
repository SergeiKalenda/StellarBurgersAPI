"""Базовый API-клиент с общей отправкой HTTP-запросов."""

import requests


class BaseApi:
    BASE_URL = "https://qa-stellarburgers.education-services.ru/api"
    TIMEOUT = 30

    def __init__(self):
        self.session = requests.Session()

    def close(self):
        self.session.close()

    def _request(self, method, path, **kwargs):
        return self.session.request(
            method=method,
            url=f"{self.BASE_URL}{path}",
            timeout=self.TIMEOUT,
            **kwargs,
        )
