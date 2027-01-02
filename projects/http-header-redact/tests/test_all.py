from fastapi.testclient import TestClient

from hdrredact.api import app
from hdrredact.core import redact_headers

client = TestClient(app)


def test_redact_headers() -> None:
    raw = "Host: example.com\nAuthorization: Bearer abc\nX-API-Key: secret\nAccept: */*"
    assert redact_headers(raw) == {
        "output": (
            "Host: example.com\nAuthorization: [REDACTED]\nX-API-Key: [REDACTED]\nAccept: */*"
        ),
        "redacted_names": ["authorization", "x-api-key"],
        "count": 2,
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Redactor" in client.get("/").text
    ok = client.post("/redact", json={"raw_headers": "Cookie: sid=123", "mask": "***"})
    assert ok.status_code == 200
    assert ok.json() == {"output": "Cookie: ***", "redacted_names": ["cookie"], "count": 1}
