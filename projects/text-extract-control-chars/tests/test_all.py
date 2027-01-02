from __future__ import annotations

from fastapi.testclient import TestClient

from ctrlchk.api import app
from ctrlchk.core import check_control_chars

client = TestClient(app)


def test_check_control_chars() -> None:
    res = check_control_chars("a\x00b\tc\nd\x7fe\x07")
    assert res == {
        "clean": False,
        "count": 3,
        "codes": [0, 127, 7],
        "stripped": "ab\tc\nde",
    }
    assert check_control_chars("ok\tline\r\n") == {
        "clean": True,
        "count": 0,
        "codes": [],
        "stripped": "ok\tline\r\n",
    }


def test_api_health_index_and_check() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Control Character Checker" in idx.text

    ok = client.post("/check", json={"text": "hi\x00!"})
    assert ok.status_code == 200
    assert ok.json() == {"clean": False, "count": 1, "codes": [0], "stripped": "hi!"}
