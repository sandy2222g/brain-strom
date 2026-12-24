import pytest
from fastapi.testclient import TestClient
from strdiff.api import app
from strdiff.core import compute_diff

client = TestClient(app)


def test_compute_diff_equal_and_changes():
    eq = compute_diff("same\ntext", "same\ntext")
    assert eq["equal"] is True
    assert eq["similarity"] == 1.0
    assert eq["added_lines"] == 0
    assert eq["removed_lines"] == 0

    diff = compute_diff("a\nb\nc", "a\nB\nc\nd", context=1)
    assert diff["equal"] is False
    assert diff["added_lines"] == 2
    assert diff["removed_lines"] == 1
    assert "@@" in diff["unified_diff"]


def test_negative_context_raises():
    with pytest.raises(ValueError):
        compute_diff("a", "b", context=-1)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/diff", json={"left": "a", "right": "b", "context": 2})
    assert ok.status_code == 200
    assert ok.json()["equal"] is False

    assert client.post("/diff", json={"left": "a", "right": "b", "context": -1}).status_code == 400
