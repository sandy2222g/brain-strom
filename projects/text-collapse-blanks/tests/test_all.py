from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from cblanks.api import app
from cblanks.core import collapse_blanks

client = TestClient(app)


def test_collapse_default_and_zero() -> None:
    res = collapse_blanks("a\n\n\n\nb", max_consecutive=1)
    assert res == {
        "output": "a\n\nb",
        "removed_lines": 2,
        "original_lines": 5,
        "output_lines": 3,
    }

    zero = collapse_blanks("a\n\nb", max_consecutive=0)
    assert zero["output"] == "a\nb"
    assert zero["removed_lines"] == 1


def test_negative_max_consecutive_raises_value_error() -> None:
    with pytest.raises(ValueError):
        collapse_blanks("a\n\nb", max_consecutive=-1)


def test_api_health_index_and_collapse() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Collapse Blanks" in idx.text

    ok = client.post("/collapse", json={"text": "a\n\n\nb", "max_consecutive": 1})
    assert ok.status_code == 200
    assert ok.json()["output"] == "a\n\nb"

    bad = client.post("/collapse", json={"text": "a", "max_consecutive": -2})
    assert bad.status_code == 400
