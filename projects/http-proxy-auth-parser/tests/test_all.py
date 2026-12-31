import pytest
from fastapi.testclient import TestClient
from proxyauth.api import app
from proxyauth.core import parse_proxy_auth

client = TestClient(app)


def test_parse_proxy_auth_cases() -> None:
    res = parse_proxy_auth('Proxy-Authenticate: Basic realm="Corp Proxy", charset="UTF-8"')
    assert res == {
        "scheme": "Basic",
        "realm": "Corp Proxy",
        "params": {"realm": "Corp Proxy", "charset": "UTF-8"},
    }

    bare = parse_proxy_auth("Negotiate")
    assert bare == {"scheme": "Negotiate", "realm": None, "params": {}}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_proxy_auth("   ")
    with pytest.raises(ValueError, match="scheme"):
        parse_proxy_auth("Proxy-Authenticate:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Proxy-Authenticate Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": 'Basic realm="X"'})
    assert ok_res.status_code == 200
    assert ok_res.json()["realm"] == "X"

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400
