from __future__ import annotations

from fastapi.testclient import TestClient

from comlines.api import app
from comlines.core import compare_lines

client = TestClient(app)


def test_compare_lines() -> None:
    left = "apple\nbanana\ncherry"
    right = "Banana\ndate\ncherry"
    assert compare_lines(left, right, ignore_case=True) == {
        "common": ["banana", "cherry"],
        "only_left": ["apple"],
        "only_right": ["date"],
        "common_count": 2,
    }
    assert compare_lines(left, right, ignore_case=False)["common"] == ["cherry"]


def test_api_health_index_and_compare() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Common Lines Comparator" in idx.text

    ok = client.post("/compare", json={"left": "a\nb", "right": "b\nc", "ignore_case": False})
    assert ok.status_code == 200
    assert ok.json() == {
        "common": ["b"],
        "only_left": ["a"],
        "only_right": ["c"],
        "common_count": 1,
    }
