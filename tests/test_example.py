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
def test_createStoreOrder():
    Request_Body = {
          "id": 10,
          "petId": 198772,
          "quantity": 7,
          "shipDate": "2026-02-21T14:18:35.723Z",
          "status": "approved",
          "complete": True
    }
    response = requests.post(f"{BASE_URL}/store/order", json=Request_Body)
    response_JSON = response.json()
    assert response.status_code == 200, f"Неверный статус код"
    assert response_JSON.get("id") == Request_Body["id"], f"Неверный id"
    assert response_JSON.get("petId") == Request_Body["petId"], f"Неверный petId"
    assert response_JSON.get("quantity") == Request_Body["quantity"], f"Неверный quantity"
    assert response_JSON.get("status") == Request_Body["status"], f"Неверный status"
    assert response_JSON.get("complete") == Request_Body["complete"], f"complete"

def test_createNewPet():
    Request_Body = {
          "id": 1,
          "name": "Buddy",
          "status": "available"
    }
    response = requests.post(f"{BASE_URL}/pet", json=Request_Body)
    response_JSON = response.json()
    assert response.status_code == 200, f"Неверный статус код"
    assert response_JSON.get("id") == Request_Body["id"], f"Неверный id"
    assert response_JSON.get("name") == Request_Body["name"], f"Неверный name"
    assert response_JSON.get("status") == Request_Body["status"], f"Неверный status"
