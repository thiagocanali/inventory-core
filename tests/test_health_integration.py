"""PostgreSQL-backed readiness integration test on disposable GitHub Actions only."""
import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text

from app.db.session import engine
from app.main import app

# An explicit allowlist is stronger than the hostname being local alone.
CI_DB_URL = "postgresql+psycopg://inventory:inventory@localhost:5432/inventory"


@pytest.mark.integration
def test_ready_with_postgresql():
    if os.getenv("GITHUB_ACTIONS") != "true" or os.getenv("DATABASE_URL") != CI_DB_URL:
        pytest.skip("Real PostgreSQL integration requires the isolated CI test service")
    with engine.connect() as connection:
        assert connection.execute(text("SELECT 1")).scalar_one() == 1
    with TestClient(app) as client:
        response = client.get("/health/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ready"}
