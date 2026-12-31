from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from linefilt.api import app
from linefilt.core import filter_lines

client = TestClient(app)


def test_filter_modes() -> None:
    text = "INFO ok\nERROR fail\nwarn slow\nerror timeout"
    assert filter_lines(text, "error", mode="contains", ignore_case=True) == {
        "output": "ERROR fail\nerror timeout",
        "matched_count": 2,
        "total_lines": 4,
    }
    assert filter_lines(text, "INFO", mode="startswith", ignore_case=False)["matched_count"] == 1
    assert filter_lines(text, "slow", mode="endswith")["output"] == "warn slow"
    assert filter_lines(text, r"^err", mode="regex", ignore_case=True)["matched_count"] == 2
    assert filter_lines(text, "error", mode="contains", invert=True)["matched_count"] == 2


def test_invalid_mode_and_regex() -> None:
    with pytest.raises(ValueError):
        filter_lines("a\nb", "a", mode="glob")
    with pytest.raises(ValueError):
        filter_lines("a\nb", "[unclosed", mode="regex")


def test_api_health_index_and_filter() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Line Filter" in idx.text

    ok = client.post("/filter", json={"text": "a\nb\nc", "pattern": "b", "mode": "contains"})
    assert ok.status_code == 200
    assert ok.json() == {"output": "b", "matched_count": 1, "total_lines": 3}

    bad = client.post("/filter", json={"text": "a", "pattern": "[", "mode": "regex"})
    assert bad.status_code == 400
