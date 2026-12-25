from __future__ import annotations

from fastapi.testclient import TestClient

from trimws.api import app
from trimws.core import clean_whitespace

client = TestClient(app)


def test_trim_and_collapse_blanks() -> None:
    res = clean_whitespace("  a  \n\n\n  b  ", trim_lines=True, collapse_blanks=True)
    assert res["output"] == "a\n\nb"
    assert res["removed_chars"] == res["original_chars"] - res["cleaned_chars"]


def test_collapse_spaces() -> None:
    res = clean_whitespace("a    b\tc", trim_lines=False, collapse_spaces=True)
    assert res["output"] == "a b c"


def test_empty_text() -> None:
    assert clean_whitespace("") == {
        "output": "",
        "original_chars": 0,
        "cleaned_chars": 0,
        "removed_chars": 0,
    }


def test_api_health_index_and_clean() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Trim Whitespace" in idx.text

    res = client.post(
        "/clean",
        json={"text": "  hi   there  ", "trim_lines": True, "collapse_spaces": True},
    )
    assert res.status_code == 200
    assert res.json()["output"] == "hi there"
