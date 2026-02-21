"""Пример тестов для функций из main.py."""

import pytest  # Библиотека для запуска тестов: ищет функции с именем test_* и выполняет их.
import requests

from main import add  # Импортируем функцию add из основного модуля, чтобы проверить её в тесте.


# Имя функции должно начинаться с test_ — тогда pytest найдёт и запустит этот тест.
def test_add_positive_numbers() -> None:
    """Проверяет сложение двух положительных чисел."""
    assert add(2, 3) == 5  # assert проверяет: если выражение ложно, тест падает с ошибкой.

def test_add_two_negative_numbers() -> None:
    """Проверяет сложение двух отрицательных чисел."""
    assert add(-100, -50) == -150

def test_add_negative_and_positive_numbers_() -> None:
    """Проверяет сложение отрицательного и положительного числа."""
    assert add(-100, 50) == -50


BASE_URL = "https://petstore.swagger.rv-school.ru/api/v3"

def test_create_store_order():
    request_body = {
        "id": 10,
        "petId": 198772,
        "quantity": 7,
        "shipDate": "2026-02-20T00:01:37.719Z",
        "status": "approved",
        "complete": True
    }

    response = requests.post(
        url=f"{BASE_URL}/store/order",
        json=request_body
    )

    response_json = response.json()

    assert response.status_code == 200
    assert response_json["id"] == 10
    assert response_json["petId"] == 198772
    assert response_json["quantity"] == 7
    assert response_json["status"] == "approved"
    assert response_json["complete"] is True

def test_createNewPet():
    Request_Body = {
          "id": 1,
          "name": "Buddy",
          "status": "available"
    }
    response = requests.post(f"{BASE_URL}/pet", json=Request_Body)
    response_JSON = response.json()
    assert response.status_code == 200, f"Неверный статус код"
    assert response_JSON["id"] == 1, f"Неверный id"
    assert response_JSON["name"] == "Buddy", f"Неверный name"
    assert response_JSON["status"] == "available", f"Неверный status"
