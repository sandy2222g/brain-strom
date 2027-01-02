from __future__ import annotations

from fastapi.testclient import TestClient

from tabchk.api import app
from tabchk.core import check_tabs

client = TestClient(app)


def test_check_tabs() -> None:
    assert check_tabs("a\n\tb\nc\n\td\te") == {
        "has_tabs": True,
        "tab_count": 3,
        "lines": [2, 4],
    }
    assert check_tabs("no tabs\nhere") == {
        "has_tabs": False,
        "tab_count": 0,
        "lines": [],
    }


def test_api_health_index_and_check() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Tab Character Checker" in idx.text

    ok = client.post("/check", json={"text": "a\t\tb"})
    assert ok.status_code == 200
    assert ok.json() == {"has_tabs": True, "tab_count": 2, "lines": [1]}
