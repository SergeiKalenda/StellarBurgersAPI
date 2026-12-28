"""Генерация уникальных email и данных пользователя."""

from uuid import uuid4


def make_email(prefix="qa_diplom"):
    return f"{prefix}_{uuid4().hex[:12]}@example.com"


def make_user_payload(email=None, password="Password123!", name="Тест"):
    return {
        "email": email or make_email(),
        "password": password,
        "name": name,
    }
