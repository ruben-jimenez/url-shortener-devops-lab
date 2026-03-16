from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "URL Shortener API is running"


def test_shorten_url():
    response = client.post(
        "/shorten",
        json={"original_url": "https://example.com"}
    )

    assert response.status_code == 201
    data = response.json()

    assert "short_code" in data
    assert "short_url" in data


def test_redirect():
    response = client.post(
        "/shorten",
        json={"original_url": "https://example.com"}
    )

    short_code = response.json()["short_code"]

    redirect_response = client.get(f"/{short_code}", follow_redirects=False)

    assert redirect_response.status_code == 307