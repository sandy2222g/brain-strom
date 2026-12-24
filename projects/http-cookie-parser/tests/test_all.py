import pytest
from cookieparse.api import app
from cookieparse.core import parse_cookie_header
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_cookie_header():
    res = parse_cookie_header("Cookie: theme=dark; lang=en")
    assert res["mode"] == "cookie"
    assert res["cookies"] == {"theme": "dark", "lang": "en"}
    assert res["warnings"] == []


def test_parse_set_cookie_with_warnings():
    res = parse_cookie_header("Set-Cookie: session=abc123; Path=/; SameSite=Lax")
    assert res["mode"] == "set_cookie"
    assert res["cookies"] == {"session": "abc123"}
    assert res["attributes"] == {"path": "/", "samesite": "Lax"}
    assert len(res["warnings"]) == 2


def test_empty_header_raises():
    with pytest.raises(ValueError):
        parse_cookie_header("   ")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/parse", json={"header": "session=1; Secure; HttpOnly"})
    assert ok.status_code == 200
    assert ok.json()["warnings"] == []

    assert client.post("/parse", json={"header": ""}).status_code == 400
