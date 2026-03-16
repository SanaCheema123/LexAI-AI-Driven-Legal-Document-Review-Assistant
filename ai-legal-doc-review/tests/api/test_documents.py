"""tests/api/test_documents.py"""
import io
import pytest
from backend import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_health(client):
    r = client.get("/api/v1/health/")
    assert r.status_code == 200
    data = r.get_json()
    assert data["status"] == "healthy"


def test_list_documents_empty(client):
    r = client.get("/api/v1/documents/")
    assert r.status_code == 200
    data = r.get_json()
    assert "documents" in data


def test_upload_invalid_extension(client):
    data = {"file": (io.BytesIO(b"test"), "test.csv")}
    r = client.post("/api/v1/documents/upload", data=data, content_type="multipart/form-data")
    assert r.status_code == 400


def test_upload_no_file(client):
    r = client.post("/api/v1/documents/upload")
    assert r.status_code == 400


def test_get_nonexistent_document(client):
    r = client.get("/api/v1/documents/nonexistent-id")
    assert r.status_code == 404
