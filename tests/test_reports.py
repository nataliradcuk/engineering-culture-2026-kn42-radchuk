from fastapi.testclient import TestClient

from app.main import app
from app.reports import build_csv
from app.storage import storage

client = TestClient(app)


def test_summary_counts_statuses():
    storage.clear()
    client.post("/items", json={"title": "Перший"})
    client.post("/items", json={"title": "Другий"})

    assert client.get("/reports/summary").json()["new"] == 2


def test_export_contains_every_item():
    storage.clear()
    assert client.post("/items", json={"title": "Перший"}).status_code == 201
    assert client.post("/items", json={"title": "Другий"}).status_code == 201
    assert len(storage.list_all()) == 2
    output = build_csv(storage.list_all())

    for item in storage.list_all():
        assert item.title in output


def test_export_rejects_path_traversal(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    storage.clear()

    response = client.get(
        "/reports/export.csv",
        params={"filename": "../outside.csv"},
    )

    assert response.status_code == 400
    assert not (tmp_path / "outside.csv").exists()


def test_export_accepts_safe_filename(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    storage.clear()
    assert client.post("/items", json={"title": "Test item"}).status_code == 201

    response = client.get(
        "/reports/export.csv",
        params={"filename": "items.csv"},
    )

    assert response.status_code == 200
    assert "Test item" in response.text
    assert (tmp_path / "exports" / "items.csv").is_file()
