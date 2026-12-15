"""Інтеграційні тести ендпойнтів сервісу."""

from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_get_nonexistent_item_returns_404():
    storage.clear()

    response = client.get("/items/999")

    assert response.status_code == 404


def test_create_item_with_empty_title_returns_422():
    storage.clear()

    response = client.post("/items", json={"title": ""})

    assert response.status_code == 422


def test_empty_storage_returns_empty_list():
    storage.clear()

    response = client.get("/items")

    assert response.status_code == 200
    assert response.json() == []


def test_created_item_preserves_description():
    storage.clear()

    response = client.post(
        "/items",
        json={
            "title": "Новий запис",
            "description": "Опис тестового запису",
        },
    )

    assert response.status_code == 201

    item_id = response.json()["id"]
    result = client.get(f"/items/{item_id}")

    assert result.status_code == 200
    assert result.json()["description"] == "Опис тестового запису"
