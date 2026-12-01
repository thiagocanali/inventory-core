"""Fast tests do not depend on a reachable PostgreSQL server."""
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.main import app

client = TestClient(app)


def test_live():
    response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["X-Request-ID"]


def test_ready_unavailable():
    with patch("app.main.engine.connect", side_effect=OperationalError("", {}, Exception())):
        response = client.get("/health/ready")
    assert response.status_code == 503
    assert response.json() == {"status": "unavailable"}


def test_ready_success_with_mock_connection():
    # A successful connection mock verifies HTTP behavior, not database availability.
    with patch("app.main.engine.connect") as connect:
        response = client.get("/health/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ready"}
    connect.return_value.__enter__.return_value.execute.assert_called_once()
