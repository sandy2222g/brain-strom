from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from quoteconv.api import app
from quoteconv.core import convert_quotes

client = TestClient(app)


def test_curly_to_straight() -> None:
    res = convert_quotes("\u201cHello,\u201d it\u2019s \u2018fine\u2019.", style="straight")
    assert res == {
        "output": '"Hello," it\'s \'fine\'.',
        "style": "straight",
        "changed_count": 5,
    }


def test_straight_to_curly() -> None:
    res = convert_quotes('"Hello," it\'s \'fine\'.', style="curly")
    assert res == {
        "output": "\u201cHello,\u201d it\u2019s \u2018fine\u2019.",
        "style": "curly",
        "changed_count": 5,
    }


def test_invalid_style_raises_value_error() -> None:
    with pytest.raises(ValueError):
        convert_quotes("hello", style="guillemet")


def test_api_health_index_and_convert() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Quote Converter" in idx.text

    ok = client.post("/convert", json={"text": "\u201chi\u201d", "style": "straight"})
    assert ok.status_code == 200
    assert ok.json() == {"output": '"hi"', "style": "straight", "changed_count": 2}

    bad = client.post("/convert", json={"text": "hi", "style": "invalid"})
    assert bad.status_code == 400
