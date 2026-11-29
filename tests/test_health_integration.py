"""PostgreSQL-backed readiness integration test."""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text

from app.db.session import engine
from app.main import app


@pytest.mark.integration
def test_ready_with_postgresql():
    # A real SQL query must be possible; no mocked engine or SQLite substitute.
    with engine.connect() as connection:
        assert connection.execute(text("SELECT 1")).scalar_one() == 1

    with TestClient(app) as client:
        response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}
