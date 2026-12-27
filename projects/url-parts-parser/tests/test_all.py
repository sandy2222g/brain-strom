import pytest
from fastapi.testclient import TestClient
from urlparts.api import app
from urlparts.core import parse_url

client = TestClient(app)


def test_parse_full_url():
    res = parse_url("https://user:pass@example.com:8443/api/v1?a=1&b=two#top")
    assert res["scheme"] == "https"
    assert res["username"] == "user"
    assert res["password"] == "pass"
    assert res["hostname"] == "example.com"
    assert res["port"] == 8443
    assert res["origin"] == "https://example.com:8443"
    assert res["path"] == "/api/v1"
    assert res["fragment"] == "top"
    assert res["params"] == [{"key": "a", "value": "1"}, {"key": "b", "value": "two"}]


def test_invalid_url_raises():
    with pytest.raises(ValueError):
        parse_url("   ")
    with pytest.raises(ValueError):
        parse_url("/relative/path")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/parse", json={"url": "https://example.com/test?x=1"})
    assert ok.status_code == 200
    assert ok.json()["origin"] == "https://example.com"

    assert client.post("/parse", json={"url": "not-a-url"}).status_code == 400
