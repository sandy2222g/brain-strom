from fastapi.testclient import TestClient

from hdrdup.api import app
from hdrdup.core import check_duplicate_headers

client = TestClient(app)


def test_check_duplicate_headers() -> None:
    raw = "Host: example.com\nSet-Cookie: a=1\nset-cookie: b=2\nX-Test: ok"
    assert check_duplicate_headers(raw) == {
        "has_duplicates": True,
        "duplicates": {"set-cookie": 2},
        "total_headers": 4,
    }
    assert check_duplicate_headers("Host: a\nAccept: */*") == {
        "has_duplicates": False,
        "duplicates": {},
        "total_headers": 2,
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Duplicate Header Checker" in client.get("/").text
    ok = client.post("/check", json={"raw_headers": "X-A: 1\nx-a: 2"})
    assert ok.status_code == 200
    assert ok.json() == {"has_duplicates": True, "duplicates": {"x-a": 2}, "total_headers": 2}
