from __future__ import annotations

from fastapi.testclient import TestClient

from httpcnt.api import app
from httpcnt.core import count_http_codes

client = TestClient(app)


def test_count_http_codes_sorted() -> None:
    text = "200 404 200 500 200 404 499 999"
    res = count_http_codes(text)
    assert res == {
        "items": [
            {"code": 200, "count": 3},
            {"code": 404, "count": 2},
            {"code": 500, "count": 1},
        ],
        "total": 6,
        "unique": 3,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "HTTP Status Code Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "201 201 404"})
    assert ok.status_code == 200
    assert ok.json() == {
        "items": [{"code": 201, "count": 2}, {"code": 404, "count": 1}],
        "total": 3,
        "unique": 2,
    }
