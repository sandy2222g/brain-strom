import pytest
from acceptlang.api import app
from acceptlang.core import negotiate_language
from fastapi.testclient import TestClient

client = TestClient(app)


def test_negotiate_language_cases() -> None:
    res = negotiate_language("en-US;q=0.7, fr-CA;q=0.9, de;q=0.5", ["en", "fr"])
    assert res["selected"] == "fr"
    assert res["parsed"][0] == {"tag": "fr-ca", "q": 0.9}

    wildcard = negotiate_language("ja;q=0.9, *;q=0.1", ["en", "es"])
    assert wildcard["selected"] == "en"

    none_match = negotiate_language("ja;q=0.9", ["en", "es"])
    assert none_match["selected"] is None


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="available"):
        negotiate_language("en", [])
    with pytest.raises(ValueError, match="Quality"):
        negotiate_language("en;q=1.5", ["en"])
    with pytest.raises(ValueError, match="Invalid quality"):
        negotiate_language("en;q=abc", ["en"])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Accept-Language" in index_res.text

    ok_res = client.post("/negotiate", json={"header": "es-MX, en;q=0.8", "available": ["en", "es"]})
    assert ok_res.status_code == 200
    assert ok_res.json()["selected"] == "es"

    bad_res = client.post("/negotiate", json={"header": "en", "available": []})
    assert bad_res.status_code == 400
