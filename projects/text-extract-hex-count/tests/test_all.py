from __future__ import annotations

from fastapi.testclient import TestClient

from hexcnt.api import app
from hexcnt.core import count_hex_colors

client = TestClient(app)


def test_count_hex_colors_sorted() -> None:
    text = "#FFF #ffffff #000 #38BDF8 #fff #000000"
    res = count_hex_colors(text)
    assert res == {
        "items": [
            {"color": "#ffffff", "count": 3},
            {"color": "#000000", "count": 2},
            {"color": "#38bdf8", "count": 1},
        ],
        "total": 6,
        "unique": 3,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Hex Color Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "#abc #AABBCC"})
    assert ok.status_code == 200
    assert ok.json() == {
        "items": [{"color": "#aabbcc", "count": 2}],
        "total": 2,
        "unique": 1,
    }
