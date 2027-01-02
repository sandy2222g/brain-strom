from fastapi.testclient import TestClient

from hdrmerge.api import app
from hdrmerge.core import merge_headers

client = TestClient(app)


def test_merge_headers() -> None:
    base = "Host: example.com\nCache-Control: max-age=60"
    override = "cache-control: no-cache\nX-New: 1"
    assert merge_headers(base, override) == {
        "output": "Host: example.com\ncache-control: no-cache\nX-New: 1",
        "overridden": ["cache-control"],
        "added": ["x-new"],
        "count": 3,
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Merger" in client.get("/").text
    ok = client.post("/merge", json={"base": "A: 1", "override": "a: 2\nB: 3"})
    assert ok.status_code == 200
    assert ok.json()["count"] == 2
