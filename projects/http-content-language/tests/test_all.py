import pytest
from clanghdr.api import app
from clanghdr.core import parse_content_language
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_content_language_cases() -> None:
    res = parse_content_language("Content-Language: en-US, en-GB, fr-CA, EN-US")
    assert res == {
        "tags": ["en-US", "en-GB", "fr-CA"],
        "primary_languages": ["en", "fr"],
        "count": 3,
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_content_language("   ")
    with pytest.raises(ValueError, match="at least one"):
        parse_content_language("Content-Language:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Content-Language Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "de-DE, en"})
    assert ok_res.status_code == 200
    assert ok_res.json()["count"] == 2

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400
