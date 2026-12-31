from __future__ import annotations

from fastapi.testclient import TestClient

from extnum.api import app
from extnum.core import extract_numbers

client = TestClient(app)


def test_extract_numbers_mixed_and_empty() -> None:
    res = extract_numbers("gain 10, loss -2.5, ratio 0.5")
    assert res == {
        "numbers": [10.0, -2.5, 0.5],
        "count": 3,
        "sum": 8.0,
        "min": -2.5,
        "max": 10.0,
    }

    assert extract_numbers("no digits here") == {
        "numbers": [],
        "count": 0,
        "sum": 0.0,
        "min": None,
        "max": None,
    }


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract Numbers" in idx.text

    ok = client.post("/extract", json={"text": "a=1 b=-3 c=4.5"})
    assert ok.status_code == 200
    assert ok.json()["count"] == 3
    assert ok.json()["max"] == 4.5
