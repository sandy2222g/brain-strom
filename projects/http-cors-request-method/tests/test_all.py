import pytest
from fastapi.testclient import TestClient

from corsreqmeth.api import app
from corsreqmeth.core import check_request_method

client = TestClient(app)


def test_check_request_method() -> None:
    assert check_request_method("get", ["GET", "POST"]) == {
        "allowed": True,
        "method": "GET",
        "is_simple": True,
    }
    assert check_request_method("delete", ["GET", "POST"]) == {
        "allowed": False,
        "method": "DELETE",
        "is_simple": False,
    }
    assert check_request_method("patch", ["*"])["allowed"] is True


def test_check_request_method_validation() -> None:
    with pytest.raises(ValueError, match="method"):
        check_request_method("   ", ["GET"])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP CORS Request-Method Checker" in client.get("/").text
    ok = client.post("/check", json={"method": "POST", "allowed": ["POST"]})
    assert ok.status_code == 200
    assert ok.json() == {"allowed": True, "method": "POST", "is_simple": True}

    bad = client.post("/check", json={"method": "", "allowed": ["GET"]})
    assert bad.status_code == 400
