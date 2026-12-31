from __future__ import annotations

from fastapi.testclient import TestClient

from lineshuf.api import app
from lineshuf.core import shuffle_lines

client = TestClient(app)


def test_shuffle_deterministic_and_drop_blank() -> None:
    text = "a\nb\n\nc\nd\ne"
    r1 = shuffle_lines(text, seed=42, drop_blank=True)
    r2 = shuffle_lines(text, seed=42, drop_blank=True)
    assert r1 == r2
    assert r1["line_count"] == 5
    assert sorted(r1["output"].splitlines()) == ["a", "b", "c", "d", "e"]

    kept = shuffle_lines(text, seed=42, drop_blank=False)
    assert kept["line_count"] == 6


def test_empty_text() -> None:
    assert shuffle_lines("") == {"output": "", "line_count": 0, "seed": None}


def test_api_health_index_and_shuffle() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Line Shuffle" in idx.text

    ok = client.post("/shuffle", json={"text": "x\ny\nz", "seed": 7, "drop_blank": True})
    assert ok.status_code == 200
    assert ok.json()["line_count"] == 3
    assert ok.json()["seed"] == 7
