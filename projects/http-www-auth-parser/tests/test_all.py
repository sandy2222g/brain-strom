import pytest
from fastapi.testclient import TestClient
from wwwauth.api import app
from wwwauth.core import parse_www_auth

client = TestClient(app)


def test_parse_www_auth_cases() -> None:
    res = parse_www_auth('WWW-Authenticate: Bearer realm="api", error="invalid_token"')
    assert res == {
        "scheme": "Bearer",
        "realm": "api",
        "params": {"realm": "api", "error": "invalid_token"},
    }

    bare = parse_www_auth("Basic")
    assert bare == {"scheme": "Basic", "realm": None, "params": {}}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_www_auth("   ")
    with pytest.raises(ValueError, match="scheme"):
        parse_www_auth("WWW-Authenticate:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "WWW-Authenticate Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": 'Basic realm="Docs"'})
    assert ok_res.status_code == 200
    assert ok_res.json()["realm"] == "Docs"

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400
