from fastapi.testclient import TestClient

from hdrlcnt.api import app
from hdrlcnt.core import count_header_lines

client = TestClient(app)


def test_count_header_lines() -> None:
    raw = "# comment\nHost: example.com\n\nnot-a-header\nAccept: */*"
    assert count_header_lines(raw) == {
        "total_lines": 5,
        "header_lines": 2,
        "blank_lines": 1,
        "comment_lines": 1,
        "invalid_lines": 1,
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Line Counter" in client.get("/").text
    ok = client.post("/count", json={"raw_headers": "Host: a\n# c"})
    assert ok.status_code == 200
    assert ok.json()["header_lines"] == 1
    assert ok.json()["comment_lines"] == 1
