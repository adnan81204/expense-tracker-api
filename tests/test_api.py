import sys
import os
import json

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from app import app

FILE_PATH = os.path.join(
    os.path.dirname(__file__),
    "../src/expenses.json"
)


def setup_function():
    with open(FILE_PATH, "w") as file:
        json.dump([], file)


def test_home():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200


def test_add_expense():
    client = app.test_client()

    response = client.post(
        "/expenses",
        json={
            "title": "Groceries",
            "amount": 500,
            "category": "Food",
            "date": "2026-08-01"
        }
    )

    assert response.status_code == 201
    assert response.get_json()["title"] == "Groceries"


def test_get_expenses():
    client = app.test_client()

    client.post(
        "/expenses",
        json={
            "title": "Food",
            "amount": 100,
            "category": "Food",
            "date": "2026-08-01"
        }
    )

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.get_json()) == 1


def test_delete_expense():
    client = app.test_client()

    client.post(
        "/expenses",
        json={
            "title": "Food",
            "amount": 100,
            "category": "Food",
            "date": "2026-08-01"
        }
    )

    response = client.delete("/expenses/1")

    assert response.status_code == 200