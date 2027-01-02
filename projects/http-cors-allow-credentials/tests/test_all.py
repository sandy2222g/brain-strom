import pytest
from fastapi.testclient import TestClient

from corscreds.api import app
from corscreds.core import check_cors_credentials

client = TestClient(app)


def test_check_cors_credentials() -> None:
    ok = check_cors_credentials("https://app.example.com", True)
    assert ok == {
        "valid": True,
        "header": "Access-Control-Allow-Credentials: true",
        "reason": "ok",
    }
    bad = check_cors_credentials("*", True)
    assert bad["valid"] is False
    assert bad["header"] is None

    no_creds = check_cors_credentials("*", False)
    assert no_creds == {"valid": True, "header": None, "reason": "ok"}


def test_check_cors_credentials_validation() -> None:
    with pytest.raises(ValueError, match="allow_origin"):
        check_cors_credentials("   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP CORS Credentials Checker" in client.get("/").text
    ok = client.post("/check", json={"allow_origin": "https://a.test", "allow_credentials": True})
    assert ok.status_code == 200
    assert ok.json()["valid"] is True

    bad = client.post("/check", json={"allow_origin": "", "allow_credentials": True})
    assert bad.status_code == 400
