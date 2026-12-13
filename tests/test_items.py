from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_created_item_is_readable_back():
    storage.clear()

    created = client.post("/items", json={"title": "Перший запис"})
    assert created.status_code == 201
    item_id = created.json()["id"]

    assert client.get("/items").json() != []
    assert client.get(f"/items/{item_id}").json()["title"] == "Перший запис"


def test_filter_items_by_status():
    storage.clear()

    client.post("/items", json={"title": "Продукти", "status": "done"})
    client.post("/items", json={"title": "Оренда", "status": "new"})

    response = client.get("/items?status=done")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["status"] == "done"
    assert response.json()[0]["title"] == "Продукти"


def test_filter_items_invalid_status():
    storage.clear()

    response = client.get("/items?status=invalid")

    assert response.status_code == 422
    assert response.json()["detail"]


def test_list_items_without_status_filter():
    storage.clear()

    client.post("/items", json={"title": "Продукти", "status": "done"})
    client.post("/items", json={"title": "Оренда", "status": "new"})
    client.post("/items", json={"title": "Транспорт", "status": "in_progress"})

    response = client.get("/items")

    assert response.status_code == 200
    assert len(response.json()) == 3
    assert {item["status"] for item in response.json()} == {
        "done", "new", "in_progress"
    }