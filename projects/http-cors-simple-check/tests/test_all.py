import pytest
from fastapi.testclient import TestClient

from corssimple.api import app
from corssimple.core import is_simple_request

client = TestClient(app)


def test_is_simple_request() -> None:
    assert is_simple_request("get", "text/plain; charset=utf-8", ["Accept"]) == {
        "is_simple": True,
        "needs_preflight": False,
        "reasons": [],
    }
    complex_req = is_simple_request("PUT", "application/json", ["Authorization"])
    assert complex_req["is_simple"] is False
    assert complex_req["needs_preflight"] is True
    assert len(complex_req["reasons"]) == 3


def test_is_simple_request_validation() -> None:
    with pytest.raises(ValueError, match="method"):
        is_simple_request("  ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP CORS Simple Request Checker" in client.get("/").text
    ok = client.post("/check", json={"method": "POST", "content_type": "text/plain"})
    assert ok.status_code == 200
    assert ok.json()["is_simple"] is True

    bad = client.post("/check", json={"method": ""})
    assert bad.status_code == 400
