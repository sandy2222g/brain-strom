import pytest
from fastapi.testclient import TestClient
from uaparse.api import app
from uaparse.core import parse_user_agent

client = TestClient(app)


def test_parse_user_agents():
    ch = parse_user_agent("Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) Chrome/120.0.0.0 Safari/537.36")
    assert ch["browser"] == "Chrome"
    assert ch["browser_version"] == "120.0.0.0"
    assert ch["os"] == "macOS"
    assert ch["device"] == "desktop"
    assert ch["is_bot"] is False

    ff = parse_user_agent("Mozilla/5.0 (Windows NT 10.0; rv:121.0) Firefox/121.0")
    assert ff["browser"] == "Firefox"
    assert ff["os"] == "Windows"

    bot = parse_user_agent("Googlebot/2.1")
    assert bot["is_bot"] is True
    assert bot["device"] == "bot"

    curl = parse_user_agent("curl/8.4.0")
    assert curl["browser"] == "curl"
    assert curl["browser_version"] == "8.4.0"


def test_empty_raises():
    with pytest.raises(ValueError):
        parse_user_agent("   ")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/parse", json={"user_agent": "curl/8.4.0"})
    assert ok.status_code == 200
    assert ok.json()["browser"] == "curl"

    assert client.post("/parse", json={"user_agent": ""}).status_code == 400
