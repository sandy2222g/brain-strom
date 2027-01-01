import pytest
from fastapi.testclient import TestClient
from refparse.api import app
from refparse.core import parse_referer

client = TestClient(app)


def test_parse_referer_cases() -> None:
    res = parse_referer("Referer: https://Example.COM:8443/docs/page?ref=nav")
    assert res == {
        "url": "https://Example.COM:8443/docs/page?ref=nav",
        "origin": "https://example.com:8443",
        "host": "example.com",
        "path": "/docs/page",
        "has_query": True,
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_referer("   ")
    with pytest.raises(ValueError, match="Invalid Referer"):
        parse_referer("/relative/path")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Referer Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "https://a.test/home"})
    assert ok_res.status_code == 200
    assert ok_res.json()["has_query"] is False

    bad_res = client.post("/parse", json={"header": "bad"})
    assert bad_res.status_code == 400
