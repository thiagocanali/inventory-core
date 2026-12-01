from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app


def test_home_without_database():
    with patch("app.main.engine.connect", side_effect=AssertionError("unexpected connection")):
        response = TestClient(app).get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "InventoryCore" in response.text
    assert 'href="/docs"' in response.text
