import pytest
from fastapi.testclient import TestClient

from bearerchal.api import app
from bearerchal.core import build_bearer_challenge

client = TestClient(app)


def test_build_bearer_challenge() -> None:
    assert build_bearer_challenge() == {"header": "Bearer", "params": {}}

    res = build_bearer_challenge(
        realm="api",
        error="invalid_token",
        error_description="Expired token",
        scope="read",
    )
    assert res["header"] == (
        'Bearer realm="api", error="invalid_token", '
        'error_description="Expired token", scope="read"'
    )
    assert res["params"]["error"] == "invalid_token"


def test_build_bearer_challenge_validation() -> None:
    with pytest.raises(ValueError, match="unknown bearer error"):
        build_bearer_challenge(error="bad_error")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Bearer Challenge Builder" in client.get("/").text
    ok = client.post("/build", json={"realm": "api", "error": "insufficient_scope"})
    assert ok.status_code == 200
    assert ok.json()["header"] == 'Bearer realm="api", error="insufficient_scope"'

    bad = client.post("/build", json={"error": "nope"})
    assert bad.status_code == 400
