import pytest
from fastapi.testclient import TestClient

from corsheaders.api import app
from corsheaders.core import build_allow_headers

client = TestClient(app)


def test_build_allow_headers() -> None:
    res = build_allow_headers([" Authorization ", "authorization", "Content-Type", ""])
    assert res == {
        "header": "Access-Control-Allow-Headers: Authorization, Content-Type",
        "headers": ["Authorization", "Content-Type"],
        "wildcard": False,
        "count": 2,
    }
    wild = build_allow_headers(["Authorization", "*"])
    assert wild == {
        "header": "Access-Control-Allow-Headers: *",
        "headers": ["*"],
        "wildcard": True,
        "count": 1,
    }


def test_build_allow_headers_validation() -> None:
    with pytest.raises(ValueError, match="headers"):
        build_allow_headers(["", "   "])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP CORS Allow-Headers Builder" in client.get("/").text
    ok = client.post("/build", json={"headers": ["X-API-Key", "Content-Type"]})
    assert ok.status_code == 200
    assert ok.json()["count"] == 2

    bad = client.post("/build", json={"headers": []})
    assert bad.status_code == 400
