from __future__ import annotations

from fastapi.testclient import TestClient

from exthttp.api import app
from exthttp.core import extract_http_codes

client = TestClient(app)


def test_extract_http_codes_by_class() -> None:
    text = "200 ok, 301 moved, 404 missing, 500 err, 200 ok, 499 nonstandard, 999 invalid"
    res = extract_http_codes(text)
    assert res == {
        "codes": [200, 301, 404, 500, 200],
        "count": 5,
        "by_class": {"1xx": 0, "2xx": 2, "3xx": 1, "4xx": 1, "5xx": 1},
    }


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract HTTP Codes" in idx.text

    ok = client.post("/extract", json={"text": "status 201 and 503"})
    assert ok.status_code == 200
    assert ok.json()["codes"] == [201, 503]
    assert ok.json()["count"] == 2
