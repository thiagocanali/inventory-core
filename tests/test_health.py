"""Fast tests do not depend on a reachable PostgreSQL server."""
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError
from sqlalchemy.exc import OperationalError

from app.core.config import Settings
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


def test_development_database_url_defaults_to_local(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    settings = Settings(environment="development", _env_file=None)
    assert settings.database_url == "postgresql+psycopg://inventory:inventory@localhost:5432/inventory"


def test_database_url_required_outside_development(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    with pytest.raises(ValidationError, match="DATABASE_URL must be set"):
        Settings(environment="production", _env_file=None)
