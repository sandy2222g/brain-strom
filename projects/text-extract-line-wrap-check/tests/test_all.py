from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from wrapchk.api import app
from wrapchk.core import check_line_width

client = TestClient(app)


def test_check_line_width() -> None:
    res = check_line_width("short\n12345678901\nok", max_width=10)
    assert res == {
        "ok": False,
        "max_width": 10,
        "longest_line": 11,
        "violations": [{"line_no": 2, "length": 11}],
    }
    assert check_line_width("", max_width=80) == {
        "ok": True,
        "max_width": 80,
        "longest_line": 0,
        "violations": [],
    }


def test_invalid_max_width_raises_value_error() -> None:
    with pytest.raises(ValueError):
        check_line_width("hi", max_width=0)


def test_api_health_index_and_check() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Line Width Checker" in idx.text

    ok = client.post("/check", json={"text": "hello", "max_width": 10})
    assert ok.status_code == 200
    assert ok.json()["ok"] is True

    bad = client.post("/check", json={"text": "hi", "max_width": 0})
    assert bad.status_code == 400
