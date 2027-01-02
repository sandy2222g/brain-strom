import pytest
from fastapi.testclient import TestClient

from corsmethods.api import app
from corsmethods.core import build_allow_methods

client = TestClient(app)


def test_build_allow_methods() -> None:
    res = build_allow_methods(["post", "GET", "get", "options"])
    assert res == {
        "header": "Access-Control-Allow-Methods: GET, POST, OPTIONS",
        "methods": ["GET", "POST", "OPTIONS"],
        "count": 3,
    }
    wild = build_allow_methods(["GET", "*"])
    assert wild == {
        "header": "Access-Control-Allow-Methods: *",
        "methods": ["*"],
        "count": 1,
    }


def test_build_allow_methods_validation() -> None:
    with pytest.raises(ValueError, match="at least one"):
        build_allow_methods(["", "  "])
    with pytest.raises(ValueError, match="unknown HTTP method"):
        build_allow_methods(["FOO"])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP CORS Allow-Methods Builder" in client.get("/").text
    ok = client.post("/build", json={"methods": ["delete", "get"]})
    assert ok.status_code == 200
    assert ok.json()["methods"] == ["GET", "DELETE"]

    bad = client.post("/build", json={"methods": ["BOGUS"]})
    assert bad.status_code == 400
