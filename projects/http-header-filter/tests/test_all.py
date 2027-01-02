import pytest
from fastapi.testclient import TestClient

from hdrfilt.api import app
from hdrfilt.core import filter_headers

client = TestClient(app)


def test_filter_headers() -> None:
    raw = "Host: example.com\nAuthorization: Bearer x\nAccept: */*"
    inc = filter_headers(raw, ["host", "ACCEPT"], mode="include")
    assert inc == {"output": "Host: example.com\nAccept: */*", "kept": 2, "removed": 1}

    exc = filter_headers(raw, ["authorization"], mode="exclude")
    assert exc == {"output": "Host: example.com\nAccept: */*", "kept": 2, "removed": 1}


def test_filter_headers_validation() -> None:
    with pytest.raises(ValueError, match="unsupported mode"):
        filter_headers("Host: a", ["host"], mode="drop")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Filter" in client.get("/").text
    ok = client.post("/filter", json={"raw_headers": "Host: a\nX-B: 1", "names": ["x-b"]})
    assert ok.status_code == 200
    assert ok.json() == {"output": "X-B: 1", "kept": 1, "removed": 1}

    bad = client.post("/filter", json={"raw_headers": "Host: a", "names": [], "mode": "bad"})
    assert bad.status_code == 400
