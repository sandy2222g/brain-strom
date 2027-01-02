from fastapi.testclient import TestClient

from hdrcrlf.api import app
from hdrcrlf.core import check_header_injection

client = TestClient(app)


def test_check_header_injection() -> None:
    assert check_header_injection("ok-value") == {
        "safe": True,
        "found": [],
        "sanitized": "ok-value",
    }
    assert check_header_injection("a\r\nb\x00c") == {
        "safe": False,
        "found": ["CR", "LF", "NUL"],
        "sanitized": "abc",
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header CRLF Checker" in client.get("/").text
    ok = client.post("/check", json={"value": "x\ny"})
    assert ok.status_code == 200
    assert ok.json() == {"safe": False, "found": ["LF"], "sanitized": "xy"}
