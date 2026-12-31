from __future__ import annotations

from fastapi.testclient import TestClient

from exthex.api import app
from exthex.core import extract_hex_colors

client = TestClient(app)


def test_extract_hex_colors_normalizes_and_dedupes() -> None:
    text = "a:#FFF b:#ffffff c:#0aB d:#38BDF8"
    assert extract_hex_colors(text, unique=True) == {
        "colors": ["#ffffff", "#00aabb", "#38bdf8"],
        "count": 3,
    }
    assert extract_hex_colors(text, unique=False)["count"] == 4


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract Hex Colors" in idx.text

    ok = client.post("/extract", json={"text": "color: #abc #AABBCC", "unique": True})
    assert ok.status_code == 200
    assert ok.json() == {"colors": ["#aabbcc"], "count": 1}
