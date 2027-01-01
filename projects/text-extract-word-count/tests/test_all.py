from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from txtwcnt.api import app
from txtwcnt.core import count_words_freq

client = TestClient(app)


def test_count_words_freq_top_n() -> None:
    res = count_words_freq("Fast api fast code FAST api", top_n=2)
    assert res == {
        "items": [{"word": "fast", "count": 3}, {"word": "api", "count": 2}],
        "total": 6,
        "unique": 3,
    }


@pytest.mark.parametrize("bad_n", [0, -1, 101])
def test_invalid_top_n_raises_value_error(bad_n: int) -> None:
    with pytest.raises(ValueError):
        count_words_freq("hello", top_n=bad_n)


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Word Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "a b a", "top_n": 5})
    assert ok.status_code == 200
    assert ok.json()["items"] == [{"word": "a", "count": 2}, {"word": "b", "count": 1}]

    bad = client.post("/count", json={"text": "a", "top_n": 0})
    assert bad.status_code == 400
