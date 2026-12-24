import pytest
from fastapi.testclient import TestClient
from wordwrap.api import app
from wordwrap.core import wrap_text

client = TestClient(app)


def test_wrap_multi_paragraph_and_prefix():
    text = "one two three four five six\n\nseven eight nine ten"
    res = wrap_text(text, width=15, prefix="> ")
    assert "\n\n" in res["output"]
    assert all(line.startswith("> ") for line in res["output"].splitlines() if line)
    assert res["max_line_length"] <= 15


def test_break_long_words():
    long_word = "supercalifragilisticexpialidocious"
    broken = wrap_text(long_word, width=10, break_long_words=True)
    assert broken["max_line_length"] <= 10


def test_invalid_width_raises():
    with pytest.raises(ValueError):
        wrap_text("hello", width=0)
    with pytest.raises(ValueError):
        wrap_text("hello", width=1001)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/wrap", json={"text": "hello world again", "width": 12})
    assert ok.status_code == 200
    assert ok.json()["lines"] == 2

    assert client.post("/wrap", json={"text": "hi", "width": 0}).status_code == 400
