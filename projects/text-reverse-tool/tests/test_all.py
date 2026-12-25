from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from txtrev.api import app
from txtrev.core import reverse_text

client = TestClient(app)


def test_reverse_chars_words_lines() -> None:
    assert reverse_text("abc", mode="chars") == {"output": "cba", "mode": "chars", "length": 3}
    assert reverse_text("one two three", mode="words") == {
        "output": "three two one",
        "mode": "words",
        "length": 13,
    }
    assert reverse_text("first\nsecond", mode="lines") == {
        "output": "second\nfirst",
        "mode": "lines",
        "length": 12,
    }


def test_invalid_mode_raises_value_error() -> None:
    with pytest.raises(ValueError):
        reverse_text("abc", mode="sentences")


def test_api_health_index_and_reverse() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Reverse Tool" in idx.text

    ok = client.post("/reverse", json={"text": "hi there", "mode": "words"})
    assert ok.status_code == 200
    assert ok.json()["output"] == "there hi"

    bad = client.post("/reverse", json={"text": "hi", "mode": "bad"})
    assert bad.status_code == 400
