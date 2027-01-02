from fastapi.testclient import TestClient

from hdrtok.api import app
from hdrtok.core import is_valid_header_name

client = TestClient(app)


def test_is_valid_header_name() -> None:
    assert is_valid_header_name("X-Custom-Header") == {
        "valid": True,
        "name": "X-Custom-Header",
        "invalid_chars": [],
    }
    assert is_valid_header_name("Bad Header:1") == {
        "valid": False,
        "name": "Bad Header:1",
        "invalid_chars": [" ", ":"],
    }
    assert is_valid_header_name("") == {"valid": False, "name": "", "invalid_chars": []}


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Token Checker" in client.get("/").text
    ok = client.post("/check", json={"name": "Content-Type"})
    assert ok.status_code == 200
    assert ok.json()["valid"] is True
