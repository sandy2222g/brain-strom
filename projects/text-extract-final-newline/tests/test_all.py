from __future__ import annotations

from fastapi.testclient import TestClient

from finnewline.api import app
from finnewline.core import check_final_newline

client = TestClient(app)


def test_check_final_newline() -> None:
    assert check_final_newline("hello") == {
        "has_final_newline": False,
        "trailing_newlines": 0,
        "ends_with_crlf": False,
        "fixed": "hello\n",
    }
    assert check_final_newline("hello\n\n") == {
        "has_final_newline": True,
        "trailing_newlines": 2,
        "ends_with_crlf": False,
        "fixed": "hello\n",
    }
    assert check_final_newline("hello\r\n") == {
        "has_final_newline": True,
        "trailing_newlines": 1,
        "ends_with_crlf": True,
        "fixed": "hello\n",
    }
    assert check_final_newline("") == {
        "has_final_newline": False,
        "trailing_newlines": 0,
        "ends_with_crlf": False,
        "fixed": "",
    }


def test_api_health_index_and_check() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Final Newline Checker" in idx.text

    ok = client.post("/check", json={"text": "hi"})
    assert ok.status_code == 200
    assert ok.json()["fixed"] == "hi\n"
