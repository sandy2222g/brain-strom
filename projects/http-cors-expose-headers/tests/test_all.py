import pytest
from fastapi.testclient import TestClient

from corexpose.api import app
from corexpose.core import build_expose_headers

client = TestClient(app)


def test_build_expose_headers() -> None:
    res = build_expose_headers([" X-Request-Id ", "x-request-id", "ETag", ""])
    assert res == {
        "header": "Access-Control-Expose-Headers: X-Request-Id, ETag",
        "headers": ["X-Request-Id", "ETag"],
        "count": 2,
    }


def test_build_expose_headers_validation() -> None:
    with pytest.raises(ValueError, match="headers"):
        build_expose_headers(["", "   "])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP CORS Expose Headers Builder" in client.get("/").text
    ok = client.post("/build", json={"headers": ["ETag", "X-Total-Count"]})
    assert ok.status_code == 200
    assert ok.json()["count"] == 2

    bad = client.post("/build", json={"headers": []})
    assert bad.status_code == 400
