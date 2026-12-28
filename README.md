# API-тесты Stellar Burgers

Тесты API учебного сервиса Stellar Burgers: `https://qa-stellarburgers.education-services.ru/api`.
Стек: Python, `requests`, `pytest`, `allure-pytest`.

## Покрытие

- `TestCreateUser` (`tests/test_create_user.py`): уникальный пользователь, дубликат, отсутствие email/password/name.
- `TestLoginUser` (`tests/test_login_user.py`): успешный логин, неверные учётные данные.
- `TestUpdateUser` (`tests/test_update_user.py`): изменение email, name и password с авторизацией; изменение каждого поля без авторизации.
- `TestCreateOrder` (`tests/test_create_order.py`): заказ с ингредиентами и без ингредиентов с авторизацией и без, неверный хеш ингредиента.
- `TestGetOrders` (`tests/test_get_orders.py`): заказы авторизованного пользователя и запрос без авторизации.

Всего 20 тестов. Для каждого эндпоинта отдельный класс и модуль. Проверяются код и тело ответа.
HTTP-запросы инкапсулированы в `api/`; тесты используют API-клиент и не вызывают `requests` напрямую.

## Запуск

```powershell
py -m pip install -r requirements.txt
py -m pytest -v
```

Настройки Allure уже в `pytest.ini`. Генерация HTML-отчёта:

```powershell
allure generate allure-results -o allure-report --clean
allure open allure-report
```

Готовый отчёт: `allure-report/index.html`. Исходные результаты: `allure-results/`.

## Результат локального прогона

`20 passed in 6.08s`, Allure: 20 passed, 0 failed, 0 skipped.
