import pytest
from fastapi.testclient import TestClient
from locresolve.api import app
from locresolve.core import resolve_location

client = TestClient(app)


def test_resolve_location_cases() -> None:
    rel = resolve_location("https://example.com/app/v1/login", "../dashboard")
    assert rel["resolved_url"] == "https://example.com/app/dashboard"
    assert rel["same_origin"] is True

    cross = resolve_location("https://example.com/a", "https://other.example/b")
    assert cross["resolved_url"] == "https://other.example/b"
    assert cross["same_origin"] is False


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        resolve_location("https://example.com", "   ")
    with pytest.raises(ValueError, match="scheme and host"):
        resolve_location("/relative/base", "/next")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Location Resolver" in index_res.text

    ok_res = client.post("/resolve", json={"base_url": "https://a.test/x", "location": "/y"})
    assert ok_res.status_code == 200
    assert ok_res.json()["resolved_url"] == "https://a.test/y"

    bad_res = client.post("/resolve", json={"base_url": "bad", "location": "/y"})
    assert bad_res.status_code == 400
