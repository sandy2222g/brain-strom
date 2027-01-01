import pytest
from cencparse.api import app
from cencparse.core import parse_content_encoding
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_content_encoding_cases() -> None:
    res = parse_content_encoding("Content-Encoding: gzip, br, foo")
    assert res == {
        "encodings": ["gzip", "br", "foo"],
        "compressed": True,
        "unknown": ["foo"],
    }

    plain = parse_content_encoding("identity")
    assert plain == {"encodings": ["identity"], "compressed": False, "unknown": []}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_content_encoding("   ")
    with pytest.raises(ValueError, match="at least one"):
        parse_content_encoding("Content-Encoding:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Content-Encoding Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "br"})
    assert ok_res.status_code == 200
    assert ok_res.json()["compressed"] is True

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400
