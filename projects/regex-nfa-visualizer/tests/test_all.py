import pytest
from fastapi.testclient import TestClient

from regexnfa.api import app
from regexnfa.core import RegexError, compile_nfa, trace_match

c = TestClient(app)


def test_compile_and_trace() -> None:
    assert trace_match("a(b|c)*d", "abcbcd")["matched"] is True
    assert trace_match("a(b|c)*d", "abce")["matched"] is False
    assert trace_match("colou?r", "color")["matched"] is True
    assert trace_match("colou?r", "colour")["matched"] is True
    with pytest.raises(RegexError):
        compile_nfa("a(b")


def test_api_endpoints() -> None:
    assert c.get("/health").json() == {"status": "ok"}
    assert c.get("/").status_code == 200
    assert c.get("/presets").json()["presets"]
    r = c.post("/match", json={"pattern": "(0|1)+", "text": "101"}).json()
    assert r["matched"] is True and len(r["steps"]) == 4
    assert c.post("/match", json={"pattern": "*abc", "text": "abc"}).status_code == 422
