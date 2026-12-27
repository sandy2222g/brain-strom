from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from jstrunesc.api import app
from jstrunesc.core import unescape_json_string

client = TestClient(app)


def test_quoted_and_unquoted_strings() -> None:
    quoted = unescape_json_string(r'"hello\n\tworld \"A\" \u0041"')
    assert quoted["output"] == 'hello\n\tworld "A" A'
    assert quoted["line_count"] == 2

    unquoted = unescape_json_string(r"line1\nline2\\end\u0041")
    assert unquoted["output"] == "line1\nline2\\endA"
    assert unquoted["line_count"] == 2


def test_invalid_escape_raises_value_error() -> None:
    with pytest.raises(ValueError):
        unescape_json_string(r"\q")
    with pytest.raises(ValueError):
        unescape_json_string(r'"\u123"')


def test_api_health_index_and_unescape() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "JSON String Unescape" in idx.text

    ok = client.post("/unescape", json={"raw": r"a\nb\u0041"})
    assert ok.status_code == 200
    assert ok.json()["output"] == "a\nbA"

    bad = client.post("/unescape", json={"raw": r"\q"})
    assert bad.status_code == 400
