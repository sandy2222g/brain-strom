"""Tests for text-extract-line-endings."""

from fastapi.testclient import TestClient

from eolcheck import detect_line_endings
from eolcheck.api import app


def test_detect_line_endings() -> None:
    assert detect_line_endings("no newlines") == {
        "crlf": 0,
        "lf": 0,
        "cr": 0,
        "dominant": "none",
    }
    assert detect_line_endings("a\r\nb\r\n") == {
        "crlf": 2,
        "lf": 0,
        "cr": 0,
        "dominant": "crlf",
    }
    assert detect_line_endings("a\nb\n") == {
        "crlf": 0,
        "lf": 2,
        "cr": 0,
        "dominant": "lf",
    }
    assert detect_line_endings("a\rb\r") == {
        "crlf": 0,
        "lf": 0,
        "cr": 2,
        "dominant": "cr",
    }
    assert detect_line_endings("a\r\nb\nc\r") == {
        "crlf": 1,
        "lf": 1,
        "cr": 1,
        "dominant": "mixed",
    }


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/detect", json={"text": "a\r\nb\n"})
    assert resp.status_code == 200
    assert resp.json() == {"crlf": 1, "lf": 1, "cr": 0, "dominant": "mixed"}
