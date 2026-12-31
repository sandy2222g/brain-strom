import pytest
from fastapi.testclient import TestClient
from pxyauth.api import app
from pxyauth.core import build_proxy_auth

client = TestClient(app)


def test_build_proxy_auth_cases() -> None:
    res = build_proxy_auth("Aladdin", "open sesame")
    assert res == {
        "header": "Basic QWxhZGRpbjpvcGVuIHNlc2FtZQ==",
        "token": "QWxhZGRpbjpvcGVuIHNlc2FtZQ==",
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        build_proxy_auth("", "pw")
    with pytest.raises(ValueError, match="must not contain"):
        build_proxy_auth("a:b", "pw")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Proxy-Authorization Builder" in index_res.text

    ok_res = client.post("/build", json={"username": "u", "password": "p"})
    assert ok_res.status_code == 200
    assert ok_res.json()["header"].startswith("Basic ")

    bad_res = client.post("/build", json={"username": "", "password": "p"})
    assert bad_res.status_code == 400
