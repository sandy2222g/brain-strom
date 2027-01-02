from fastapi.testclient import TestClient

from hdrsort.api import app
from hdrsort.core import sort_headers

client = TestClient(app)


def test_sort_headers() -> None:
    raw = "X-Custom: 1\nAccept: */*\nhost: example.com"
    assert sort_headers(raw) == {
        "output": "Accept: */*\nhost: example.com\nX-Custom: 1",
        "count": 3,
    }
    assert sort_headers(raw, reverse=True)["output"] == (
        "X-Custom: 1\nhost: example.com\nAccept: */*"
    )


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Sorter" in client.get("/").text
    ok = client.post("/sort", json={"raw_headers": "Z: 1\nA: 2"})
    assert ok.status_code == 200
    assert ok.json() == {"output": "A: 2\nZ: 1", "count": 2}
