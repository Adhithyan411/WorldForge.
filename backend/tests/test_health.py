"""Tests for the GET /health endpoint."""

from fastapi.testclient import TestClient

from app.main import app


def test_health_check_returns_ok() -> None:
    """Verify GET /health returns 200 OK with expected metadata."""
    client = TestClient(app)
    response = client.get("/health")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["service"] == "WorldForge Backend"
    assert payload["version"] == "0.1.0"
    assert "environment" in payload
    assert "timestamp" in payload
