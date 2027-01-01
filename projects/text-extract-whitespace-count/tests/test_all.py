from __future__ import annotations

from fastapi.testclient import TestClient

from wscnt.api import app
from wscnt.core import count_whitespace

client = TestClient(app)


def test_count_whitespace() -> None:
    res = count_whitespace("a b\tc\r\nd ")
    assert res == {
        "total": 5,
        "spaces": 2,
        "tabs": 1,
        "newlines": 1,
        "carriage_returns": 1,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Whitespace Counter" in idx.text

    ok = client.post("/count", json={"text": "a b\n\tc"})
    assert ok.status_code == 200
    assert ok.json() == {
        "total": 3,
        "spaces": 1,
        "tabs": 1,
        "newlines": 1,
        "carriage_returns": 0,
    }
