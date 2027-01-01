import pytest
from clencalc.api import app
from clencalc.core import compute_content_length
from fastapi.testclient import TestClient

client = TestClient(app)


def test_compute_content_length_cases() -> None:
    res = compute_content_length("café", encoding="utf-8")
    assert res == {
        "content_length": 5,
        "char_count": 4,
        "encoding": "utf-8",
        "header": "Content-Length: 5",
    }

    latin = compute_content_length("café", encoding="latin-1")
    assert latin["content_length"] == 4


def test_invalid_encoding_raises() -> None:
    with pytest.raises(ValueError, match="Cannot encode"):
        compute_content_length("hello", encoding="bogus-enc")
    with pytest.raises(ValueError, match="Cannot encode"):
        compute_content_length("café", encoding="ascii")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Content-Length Calculator" in index_res.text

    ok_res = client.post("/compute", json={"text": "hello", "encoding": "utf-8"})
    assert ok_res.status_code == 200
    assert ok_res.json()["content_length"] == 5

    bad_res = client.post("/compute", json={"text": "café", "encoding": "ascii"})
    assert bad_res.status_code == 400
