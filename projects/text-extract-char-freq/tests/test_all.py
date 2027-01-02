from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from charfreq.api import app
from charfreq.core import char_frequency

client = TestClient(app)


def test_char_frequency_top_n() -> None:
    res = char_frequency("a b a c a b", top_n=2, ignore_whitespace=True)
    assert res == {
        "items": [{"char": "a", "count": 3}, {"char": "b", "count": 2}],
        "total": 6,
        "unique": 3,
    }


@pytest.mark.parametrize("bad_n", [0, -1, 101])
def test_invalid_top_n_raises_value_error(bad_n: int) -> None:
    with pytest.raises(ValueError):
        char_frequency("abc", top_n=bad_n)


def test_api_health_index_and_analyze() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Character Frequency Analyzer" in idx.text

    ok = client.post("/analyze", json={"text": "aba", "top_n": 5, "ignore_whitespace": True})
    assert ok.status_code == 200
    assert ok.json() == {
        "items": [{"char": "a", "count": 2}, {"char": "b", "count": 1}],
        "total": 3,
        "unique": 2,
    }

    bad = client.post("/analyze", json={"text": "a", "top_n": 0})
    assert bad.status_code == 400
