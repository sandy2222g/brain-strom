import pytest
from fastapi.testclient import TestClient

from preflight.api import app
from preflight.core import check_preflight

client = TestClient(app)


def test_check_preflight_allowed_and_denied() -> None:
    res = check_preflight(
        "post",
        "https://app.example.com",
        ["https://app.example.com"],
        ["GET", "POST"],
    )
    assert res["allowed"] is True
    assert res["origin_ok"] is True
    assert res["method_ok"] is True
    assert res["headers"]["Access-Control-Allow-Origin"] == "https://app.example.com"
    assert res["headers"]["Access-Control-Allow-Methods"] == "GET, POST"

    denied = check_preflight(
        "DELETE",
        "https://evil.example.com",
        ["https://app.example.com"],
        ["GET", "POST"],
    )
    assert denied["allowed"] is False
    assert denied["origin_ok"] is False
    assert denied["method_ok"] is False
    assert denied["headers"] == {}


def test_check_preflight_validation() -> None:
    with pytest.raises(ValueError, match="method"):
        check_preflight("", "https://app.example.com", ["*"], ["GET"])
    with pytest.raises(ValueError, match="origin"):
        check_preflight("GET", "   ", ["*"], ["GET"])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP CORS Preflight Checker" in client.get("/").text
    ok = client.post(
        "/check",
        json={
            "method": "GET",
            "origin": "https://a.test",
            "allowed_origins": ["*"],
            "allowed_methods": ["GET"],
        },
    )
    assert ok.status_code == 200
    assert ok.json()["headers"]["Access-Control-Allow-Origin"] == "*"

    bad = client.post(
        "/check",
        json={
            "method": "",
            "origin": "https://a.test",
            "allowed_origins": [],
            "allowed_methods": [],
        },
    )
    assert bad.status_code == 400
