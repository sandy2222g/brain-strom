from fastapi.testclient import TestClient

from hdrcnt.api import app
from hdrcnt.core import count_headers

client = TestClient(app)


def test_count_headers() -> None:
    raw = "HTTP/1.1 200 OK\nHost: example.com\n\nSet-Cookie: a=1\nset-cookie: b=2"
    assert count_headers(raw) == {
        "total_lines": 3,
        "unique_names": 2,
        "names": ["host", "set-cookie"],
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Counter" in client.get("/").text
    ok = client.post("/count", json={"raw_headers": "Host: a\nAccept: */*"})
    assert ok.status_code == 200
    assert ok.json() == {"total_lines": 2, "unique_names": 2, "names": ["host", "accept"]}
