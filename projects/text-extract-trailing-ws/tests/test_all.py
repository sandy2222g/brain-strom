from __future__ import annotations

from fastapi.testclient import TestClient

from trailws.api import app
from trailws.core import check_trailing_whitespace

client = TestClient(app)


def test_check_trailing_whitespace() -> None:
    assert check_trailing_whitespace("a\nb \nc\nd\t") == {
        "ok": False,
        "count": 2,
        "lines": [2, 4],
    }
    assert check_trailing_whitespace("clean\nlines") == {
        "ok": True,
        "count": 0,
        "lines": [],
    }


def test_api_health_index_and_check() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Trailing Whitespace Checker" in idx.text

    ok = client.post("/check", json={"text": "hi \nbye"})
    assert ok.status_code == 200
    assert ok.json() == {"ok": False, "count": 1, "lines": [1]}
