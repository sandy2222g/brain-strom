"""Tests for text-extract-base64-valid."""

from fastapi.testclient import TestClient

from b64val import is_valid_base64
from b64val.api import app


def test_is_valid_base64() -> None:
    assert is_valid_base64("aGVsbG8=") == {
        "valid": True,
        "decoded_bytes": 5,
        "error": None,
    }
    bad = is_valid_base64("not!base64!")
    assert bad["valid"] is False
    assert bad["decoded_bytes"] is None
    assert bad["error"] is not None


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/check", json={"text": "aGVsbG8=", "urlsafe": False})
    assert resp.status_code == 200
    assert resp.json() == {"valid": True, "decoded_bytes": 5, "error": None}
