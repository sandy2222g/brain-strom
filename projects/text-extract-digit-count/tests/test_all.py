from __future__ import annotations

from fastapi.testclient import TestClient

from digitcnt.api import app
from digitcnt.core import count_digits

client = TestClient(app)


def test_count_digits() -> None:
    res = count_digits("a1b22c3330")
    assert res["total"] == 7
    assert res["most_common"] == "3"
    assert res["by_digit"]["3"] == 3
    assert res["by_digit"]["0"] == 1
    assert res["by_digit"]["9"] == 0

    empty = count_digits("no digits")
    assert empty["total"] == 0
    assert empty["most_common"] is None


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Digit Counter" in idx.text

    ok = client.post("/count", json={"text": "777 1"})
    assert ok.status_code == 200
    assert ok.json()["total"] == 4
    assert ok.json()["most_common"] == "7"
