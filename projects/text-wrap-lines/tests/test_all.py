from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from wraplines.api import app
from wraplines.core import wrap_lines

client = TestClient(app)


def test_wrap_preserves_blank_lines() -> None:
    text = "one two three four five six\n\nseven eight"
    res = wrap_lines(text, width=15)
    assert res["width"] == 15
    assert res["original_lines"] == 3
    assert res["output_lines"] == 4
    assert res["output"].splitlines()[2] == ""


@pytest.mark.parametrize("bad_width", [0, 9, 501])
def test_invalid_width_raises_value_error(bad_width: int) -> None:
    with pytest.raises(ValueError):
        wrap_lines("hello", width=bad_width)


def test_api_health_index_and_wrap() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Wrap Lines" in idx.text

    ok = client.post("/wrap", json={"text": "alpha beta gamma", "width": 10})
    assert ok.status_code == 200
    assert "\n" in ok.json()["output"]

    bad = client.post("/wrap", json={"text": "hi", "width": 5})
    assert bad.status_code == 400
