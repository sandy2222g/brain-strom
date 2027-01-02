from fastapi.testclient import TestClient

from hdrdiff.api import app
from hdrdiff.core import diff_headers

client = TestClient(app)


def test_diff_headers() -> None:
    left = "Host: example.com\nCache-Control: max-age=60\nX-Old: 1"
    right = "host: example.com\nCache-Control: max-age=300\nX-New: 2"
    assert diff_headers(left, right) == {
        "added": {"x-new": "2"},
        "removed": {"x-old": "1"},
        "changed": [{"name": "cache-control", "left": "max-age=60", "right": "max-age=300"}],
        "unchanged": ["host"],
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Diff" in client.get("/").text
    ok = client.post("/diff", json={"left": "A: 1", "right": "A: 2"})
    assert ok.status_code == 200
    assert ok.json()["changed"] == [{"name": "a", "left": "1", "right": "2"}]
