from fastapi.testclient import TestClient

from hdrstrip.api import app
from hdrstrip.core import strip_empty_headers

client = TestClient(app)


def test_strip_empty_headers() -> None:
    raw = "Host: example.com\nX-Empty:\nX-Blank:   \nAccept: */*"
    assert strip_empty_headers(raw) == {
        "output": "Host: example.com\nAccept: */*",
        "removed": ["X-Empty", "X-Blank"],
        "kept": 2,
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Empty Header Stripper" in client.get("/").text
    ok = client.post("/strip", json={"raw_headers": "Host: a\nX-None: "})
    assert ok.status_code == 200
    assert ok.json() == {"output": "Host: a", "removed": ["X-None"], "kept": 1}
