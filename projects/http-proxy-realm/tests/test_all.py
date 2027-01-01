import pytest
from fastapi.testclient import TestClient

from pxyrealm.api import app
from pxyrealm.core import build_proxy_challenge

client = TestClient(app)


def test_build_proxy_challenge() -> None:
    res = build_proxy_challenge("Proxy", scheme="Basic")
    assert res == {"header": 'Basic realm="Proxy"', "realm": "Proxy", "scheme": "Basic"}

    dig = build_proxy_challenge('Corp "Net"', scheme="Digest")
    assert dig["header"] == 'Digest realm="Corp \\"Net\\""'
    assert dig["scheme"] == "Digest"


def test_build_proxy_challenge_validation() -> None:
    with pytest.raises(ValueError, match="realm"):
        build_proxy_challenge("  ")
    with pytest.raises(ValueError, match="unsupported proxy scheme"):
        build_proxy_challenge("Proxy", scheme="Bearer")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Proxy Realm Builder" in client.get("/").text
    ok = client.post("/build", json={"realm": "Edge", "scheme": "Digest"})
    assert ok.status_code == 200
    assert ok.json()["header"] == 'Digest realm="Edge"'

    bad = client.post("/build", json={"realm": "Edge", "scheme": "NTLM"})
    assert bad.status_code == 400
